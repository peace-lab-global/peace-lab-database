#!/usr/bin/env python3
"""
为所有专业介绍.md添加"相关专业"关联链接
"""

from pathlib import Path
from collections import defaultdict

# 手动维护的跨类关联映射（补充同大类无法覆盖的重要关联）
CROSS_LINKS = {
    "01-FineArts/01-Painting": [("01-FineArts/04-ChinesePainting", "中国画"), ("01-FineArts/02-Sculpture", "雕塑")],
    "01-FineArts/04-ChinesePainting": [("01-FineArts/03-Calligraphy", "书法学"), ("01-FineArts/01-Painting", "绘画")],
    "01-FineArts/06-Photography": [("06-NewMediaArts/01-PhotographyMedia", "摄影媒体"), ("01-FineArts/01-Painting", "绘画")],
    "01-FineArts/07-Illustration": [("02-Design/01-VisualCommunication", "视觉传达设计"), ("04-TheatreFilmTV/04-Animation", "动画")],
    "02-Design/01-VisualCommunication": [("01-FineArts/07-Illustration", "插画"), ("02-Design/05-DigitalMediaArt", "数字媒体艺术")],
    "02-Design/04-FashionDesign": [("02-Design/08-TextileDesign", "纺织品设计"), ("02-Design/07-JewelryDesign", "珠宝设计")],
    "02-Design/05-DigitalMediaArt": [("06-NewMediaArts/02-GameDesign", "游戏设计"), ("06-NewMediaArts/04-InteractiveArt", "交互艺术")],
    "02-Design/09-Architecture": [("02-Design/02-EnvironmentDesign", "环境设计"), ("02-Design/03-ProductDesign", "产品设计")],
    "03-MusicDance/01-MusicPerformance": [("03-MusicDance/05-Composition", "作曲"), ("04-TheatreFilmTV/06-MusicalTheatre", "音乐剧")],
    "03-MusicDance/03-Dance": [("03-MusicDance/04-Choreography", "舞蹈编导"), ("04-TheatreFilmTV/08-StageDesign", "舞台设计")],
    "04-TheatreFilmTV/01-Drama": [("04-TheatreFilmTV/02-FilmDirecting", "戏剧影视导演"), ("04-TheatreFilmTV/08-StageDesign", "舞台设计")],
    "04-TheatreFilmTV/02-FilmDirecting": [("04-TheatreFilmTV/05-FilmProduction", "影视制作"), ("04-TheatreFilmTV/06-Screenwriting", "编剧")],
    "04-TheatreFilmTV/04-Animation": [("06-NewMediaArts/02-GameDesign", "游戏设计"), ("01-FineArts/07-Illustration", "插画")],
    "04-TheatreFilmTV/05-FilmProduction": [("04-TheatreFilmTV/07-SoundDesign", "声音设计"), ("04-TheatreFilmTV/02-FilmDirecting", "戏剧影视导演")],
    "04-TheatreFilmTV/06-Screenwriting": [("04-TheatreFilmTV/02-FilmDirecting", "戏剧影视导演"), ("04-TheatreFilmTV/01-Drama", "戏剧学")],
    "04-TheatreFilmTV/07-SoundDesign": [("04-TheatreFilmTV/05-FilmProduction", "影视制作"), ("03-MusicDance/01-MusicPerformance", "音乐表演")],
    "04-TheatreFilmTV/08-StageDesign": [("02-Design/02-EnvironmentDesign", "环境设计"), ("04-TheatreFilmTV/01-Drama", "戏剧学")],
    "05-ArtTheory/01-ArtHistory": [("09-CuratorialMuseum/01-CuratorialStudies", "策展研究"), ("05-ArtTheory/02-ArtManagement", "艺术管理")],
    "05-ArtTheory/02-ArtManagement": [("09-CuratorialMuseum/02-MuseumStudies", "博物馆研究"), ("05-ArtTheory/01-ArtHistory", "艺术史论")],
    "06-NewMediaArts/01-PhotographyMedia": [("01-FineArts/06-Photography", "摄影"), ("06-NewMediaArts/04-InteractiveArt", "交互艺术")],
    "06-NewMediaArts/02-GameDesign": [("06-NewMediaArts/03-VR-AR-Art", "虚拟现实与增强现实艺术"), ("04-TheatreFilmTV/04-Animation", "动画")],
    "06-NewMediaArts/03-VR-AR-Art": [("06-NewMediaArts/04-InteractiveArt", "交互艺术"), ("06-NewMediaArts/02-GameDesign", "游戏设计")],
    "06-NewMediaArts/04-InteractiveArt": [("10-Interdisciplinary/01-ArtAndTechnology", "艺术与技术"), ("06-NewMediaArts/03-VR-AR-Art", "虚拟现实与增强现实艺术")],
    "08-ArtEducation/01-ArtEducation": [("08-ArtEducation/02-HigherArtEducation", "高等艺术教育"), ("01-FineArts/01-Painting", "绘画")],
    "09-CuratorialMuseum/01-CuratorialStudies": [("09-CuratorialMuseum/02-MuseumStudies", "博物馆研究"), ("05-ArtTheory/01-ArtHistory", "艺术史论")],
    "09-CuratorialMuseum/02-MuseumStudies": [("09-CuratorialMuseum/01-CuratorialStudies", "策展研究"), ("05-ArtTheory/02-ArtManagement", "艺术管理")],
    "10-Interdisciplinary/01-ArtAndTechnology": [("06-NewMediaArts/04-InteractiveArt", "交互艺术"), ("06-NewMediaArts/02-GameDesign", "游戏设计")],
    "10-Interdisciplinary/02-SocialPracticeArt": [("08-ArtEducation/01-ArtEducation", "艺术教育"), ("02-Design/01-VisualCommunication", "视觉传达设计")],
}

# 子目录名到中文名的映射
SUBCATEGORY_NAMES = {
    "01-DrawingFoundation": "素描基础",
    "02-DesignFoundation": "设计基础",
    "03-SpatialDynamics": "空间动态",
    "04-CriticalTheoryIntro": "批判理论导论",
    "05-ArtHistorySurvey": "艺术史概论",
    "01-Painting": "绘画",
    "02-Sculpture": "雕塑",
    "03-Calligraphy": "书法学",
    "04-ChinesePainting": "中国画",
    "05-Printmaking": "版画",
    "06-Photography": "摄影",
    "07-Illustration": "插画",
    "08-Ceramics": "陶瓷",
    "01-VisualCommunication": "视觉传达设计",
    "02-EnvironmentDesign": "环境设计",
    "03-ProductDesign": "产品设计",
    "04-FashionDesign": "服装与服饰设计",
    "05-DigitalMediaArt": "数字媒体艺术",
    "06-IndustrialDesign": "工业设计",
    "07-JewelryDesign": "珠宝设计",
    "08-TextileDesign": "纺织品设计",
    "09-Architecture": "建筑学",
    "01-MusicPerformance": "音乐表演",
    "02-Musicology": "音乐学",
    "03-Dance": "舞蹈学",
    "04-Choreography": "舞蹈编导",
    "05-Composition": "作曲",
    "06-MusicalTheatre": "音乐剧",
    "01-Drama": "戏剧学",
    "02-FilmDirecting": "戏剧影视导演",
    "03-Broadcasting": "广播电视编导",
    "04-Animation": "动画",
    "05-FilmProduction": "影视制作",
    "06-Screenwriting": "编剧",
    "07-SoundDesign": "声音设计",
    "08-StageDesign": "舞台设计",
    "01-ArtHistory": "艺术史论",
    "02-ArtManagement": "艺术管理",
    "01-PhotographyMedia": "摄影媒体",
    "02-GameDesign": "游戏设计",
    "03-VR-AR-Art": "虚拟现实与增强现实艺术",
    "04-InteractiveArt": "交互艺术",
    "01-ArtEducation": "艺术教育",
    "02-HigherArtEducation": "高等艺术教育",
    "01-CuratorialStudies": "策展研究",
    "02-MuseumStudies": "博物馆研究",
    "01-ArtAndTechnology": "艺术与技术",
    "02-SocialPracticeArt": "社会实践艺术",
}


def get_related_in_category(all_files: list, category: str, current_sub: str) -> list:
    """获取同一大类内的其他专业介绍文件"""
    siblings = []
    for fp in all_files:
        parts = fp.parts
        if len(parts) >= 2 and parts[0] == category:
            sub = parts[1]
            if sub != current_sub and sub in SUBCATEGORY_NAMES:
                siblings.append(("/".join(parts[:2]), SUBCATEGORY_NAMES[sub]))
    return siblings[:2]


def build_links(current_path: str, cross: list, siblings: list) -> str:
    """构建 Markdown 链接列表"""
    lines = ["\n## 相关专业\n"]
    seen = set()
    for rel_path, name in cross + siblings:
        if rel_path in seen:
            continue
        seen.add(rel_path)
        # 计算相对路径
        depth = len(current_path.split("/")) - 1
        prefix = "../" * depth
        lines.append(f"- [{name}]({prefix}{rel_path}/专业介绍.md) — 关联方向")
    lines.append("")
    return "\n".join(lines)


def main():
    root = Path(".")
    all_intro_files = list(root.rglob("专业介绍.md"))
    all_intro_files = [f for f in all_intro_files if ".git" not in f.parts]

    # 建立大类索引
    category_files = defaultdict(list)
    for fp in all_intro_files:
        if len(fp.parts) >= 3:
            category_files[fp.parts[0]].append(fp)

    modified = 0
    skipped = 0

    for fp in all_intro_files:
        text = fp.read_text(encoding="utf-8")
        if "## 相关专业" in text:
            skipped += 1
            continue

        parts = fp.parts
        if len(parts) < 3:
            continue

        category = parts[0]
        subcategory = parts[1]
        current_path = f"{category}/{subcategory}"

        # 跳过 07-ArtInstituteGlobal
        if category == "07-ArtInstituteGlobal":
            continue

        cross = CROSS_LINKS.get(current_path, [])
        siblings = get_related_in_category(category_files[category], category, subcategory)
        # 优先使用跨类关联，若不足则用同大类补充到2-3个
        links_text = build_links(current_path, cross, siblings)

        fp.write_text(text.rstrip() + "\n" + links_text, encoding="utf-8")
        modified += 1

    print(f"已添加相关专业链接: {modified}")
    print(f"已跳过（已有）: {skipped}")


if __name__ == "__main__":
    main()
