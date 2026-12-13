#!/usr/bin/env python3
"""
为所有目录自动生成 .pages 文件，用于 mkdocs-awesome-pages-plugin 的导航控制
"""

from pathlib import Path

# 大类中文名映射
CATEGORY_TITLES = {
    "00-FoundationStudies": "基础学部",
    "01-FineArts": "美术学类",
    "02-Design": "设计学类",
    "03-MusicDance": "音乐与舞蹈学类",
    "04-TheatreFilmTV": "戏剧与影视学类",
    "05-ArtTheory": "艺术学理论类",
    "06-NewMediaArts": "新媒体艺术类",
    "07-ArtInstituteGlobal": "全球艺术院校",
    "08-ArtEducation": "艺术教育类",
    "09-CuratorialMuseum": "策展与博物馆类",
    "10-Interdisciplinary": "跨学科艺术类",
}

# 专业中文名映射
SUBCATEGORY_TITLES = {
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
    "01-NorthAmerica": "北美地区",
    "02-UK-Europe": "英国与欧洲",
    "03-AsiaPacific": "亚太地区",
    "04-OtherRegions": "其他区域",
}

# 基础核心文档文件名集合
BASE_DOC_NAMES = {
    "核心技法.md", "设计基础理论.md", "核心技法与表演训练.md",
    "核心技法与创作训练.md", "研究方法与学术写作.md", "技术基础与工具链.md",
    "教学方法与课程设计.md", "策展方法与展览实务.md", "核心训练方法.md",
    "构成与视觉语言.md", "空间建构与模型.md", "批判性阅读与写作.md",
    "图像分析与研究方法.md",
}


def get_doc_sort_key(filename: str) -> tuple:
    """返回文档排序键值，越小越靠前"""
    if filename == "专业介绍.md":
        return (0, filename)
    if filename in BASE_DOC_NAMES:
        return (1, filename)
    if filename == "课程体系与学年规划.md":
        return (2, filename)
    if filename == "核心理论与批判性思维.md":
        return (3, filename)
    if filename == "实践项目与工作室.md":
        return (4, filename)
    if filename == "毕业要求与职业发展.md":
        return (5, filename)
    return (6, filename)


def generate_pages_for_category(cat_dir: Path) -> bool:
    """为大类目录生成 .pages"""
    title = CATEGORY_TITLES.get(cat_dir.name)
    if not title:
        return False
    pages_file = cat_dir / ".pages"
    # 排序子目录
    subdirs = sorted([d.name for d in cat_dir.iterdir() if d.is_dir() and not d.name.startswith(".")])
    content = f"title: {title}\n"
    if subdirs:
        content += "nav:\n"
        for sd in subdirs:
            sub_title = SUBCATEGORY_TITLES.get(sd, sd)
            content += f"  - {sub_title}: {sd}\n"
    pages_file.write_text(content, encoding="utf-8")
    return True


def generate_pages_for_subcategory(sub_dir: Path) -> bool:
    """为专业目录生成 .pages"""
    title = SUBCATEGORY_TITLES.get(sub_dir.name)
    if not title:
        return False
    pages_file = sub_dir / ".pages"
    # 排序md文件
    md_files = sorted(
        [f.name for f in sub_dir.iterdir() if f.is_file() and f.suffix == ".md" and not f.name.startswith(".")],
        key=get_doc_sort_key
    )
    content = f"title: {title}\n"
    if md_files:
        content += "nav:\n"
        for mf in md_files:
            content += f"  - {mf}\n"
    pages_file.write_text(content, encoding="utf-8")
    return True


def generate_pages_for_region(region_dir: Path) -> bool:
    """为地区子目录生成 .pages"""
    title = SUBCATEGORY_TITLES.get(region_dir.name)
    if not title:
        return False
    pages_file = region_dir / ".pages"
    md_files = sorted(
        [f.name for f in region_dir.iterdir() if f.is_file() and f.suffix == ".md" and not f.name.startswith(".")],
        key=get_doc_sort_key
    )
    content = f"title: {title}\n"
    if md_files:
        content += "nav:\n"
        for mf in md_files:
            content += f"  - {mf}\n"
    pages_file.write_text(content, encoding="utf-8")
    return True


def main():
    root = Path(".")
    created = 0
    skipped = 0

    # 遍历大类目录
    for cat_dir in sorted(root.iterdir()):
        if not cat_dir.is_dir():
            continue
        if cat_dir.name.startswith(".") or cat_dir.name in {"docs", "site", "scripts", ".venv", ".github"}:
            continue

        # 为大类生成 .pages
        if generate_pages_for_category(cat_dir):
            created += 1

        # 为子专业生成 .pages
        for sub_dir in sorted(cat_dir.iterdir()):
            if not sub_dir.is_dir() or sub_dir.name.startswith("."):
                continue
            if generate_pages_for_subcategory(sub_dir):
                created += 1
            # 为07-ArtInstituteGlobal下的地区目录生成
            if cat_dir.name == "07-ArtInstituteGlobal":
                for region_dir in sorted(sub_dir.iterdir()):
                    if not region_dir.is_dir() or region_dir.name.startswith("."):
                        continue
                    if generate_pages_for_region(region_dir):
                        created += 1

    print(f"已创建 .pages 文件: {created}")
    print(f"已跳过: {skipped}")


if __name__ == "__main__":
    main()
