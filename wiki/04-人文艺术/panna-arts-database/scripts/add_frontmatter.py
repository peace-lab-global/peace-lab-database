#!/usr/bin/env python3
"""
为所有 Markdown 文档批量添加 YAML Frontmatter
"""

import os
import re
from pathlib import Path
from datetime import datetime

# 目录名到中文大类标签的映射
CATEGORY_TAGS = {
    "00-FoundationStudies": ["基础学部", "预科", "Foundation"],
    "01-FineArts": ["美术学", "纯艺术", "Fine Arts"],
    "02-Design": ["设计学", "Design"],
    "03-MusicDance": ["音乐与舞蹈学", "Music", "Dance"],
    "04-TheatreFilmTV": ["戏剧与影视学", "Theatre", "Film", "TV"],
    "05-ArtTheory": ["艺术学理论", "Art Theory"],
    "06-NewMediaArts": ["新媒体艺术", "New Media", "Digital Art"],
    "07-ArtInstituteGlobal": ["全球艺术院校", "Art School", "留学"],
    "08-ArtEducation": ["艺术教育", "Art Education"],
    "09-CuratorialMuseum": ["策展与博物馆", "Curatorial", "Museum"],
    "10-Interdisciplinary": ["跨学科艺术", "Interdisciplinary", "跨界"],
}

# 文件名到 doc_type 的映射
DOC_TYPE_MAP = {
    "专业介绍.md": "专业介绍",
    "课程体系与学年规划.md": "课程体系与学年规划",
    "核心理论与批判性思维.md": "核心理论与批判性思维",
    "实践项目与工作室.md": "实践项目与工作室",
    "毕业要求与职业发展.md": "毕业要求与职业发展",
    # 基础核心文档（统一归类）
    "核心技法.md": "基础核心文档",
    "设计基础理论.md": "基础核心文档",
    "核心技法与表演训练.md": "基础核心文档",
    "核心技法与创作训练.md": "基础核心文档",
    "研究方法与学术写作.md": "基础核心文档",
    "技术基础与工具链.md": "基础核心文档",
    "教学方法与课程设计.md": "基础核心文档",
    "策展方法与展览实务.md": "基础核心文档",
    # 基础学部特殊命名
    "核心训练方法.md": "基础核心文档",
    "构成与视觉语言.md": "基础核心文档",
    "空间建构与模型.md": "基础核心文档",
    "批判性阅读与写作.md": "基础核心文档",
    "图像分析与研究方法.md": "基础核心文档",
    # 07-ArtInstituteGlobal
    "院校名录与特色.md": "院校名录",
    "申请指南.md": "申请指南",
    "奖学金与资助.md": "奖学金指南",
    "国际交流项目.md": "国际交流",
    "院校指南.md": "院校指南",
}

# 子目录名到中文专业名的映射（补充常见专业）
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
    "01-NorthAmerica": "北美地区",
    "02-UK-Europe": "英国与欧洲",
    "03-AsiaPacific": "亚太地区",
    "04-OtherRegions": "其他区域",
}


def extract_title(content: str) -> str:
    """从内容中提取 H1 标题"""
    match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
    if match:
        return match.group(1).strip()
    return ""


def extract_ref_schools(content: str) -> list:
    """从 > 参照院校：行提取院校列表"""
    match = re.search(r">\s*参照院校[:：]\s*(.+)$", content, re.MULTILINE)
    if not match:
        return []
    line = match.group(1)
    # 按 / 或 、或 | 分割，清理
    schools = re.split(r"[/、|\\]", line)
    schools = [s.strip().strip("*") for s in schools if s.strip()]
    # 去重并限制数量
    seen = set()
    result = []
    for s in schools:
        if s not in seen and len(result) < 8:
            seen.add(s)
            result.append(s)
    return result


def generate_tags(category: str, subcategory: str, doc_type: str, title: str) -> list:
    """生成标签列表"""
    tags = []
    # 专业名
    sub_name = SUBCATEGORY_NAMES.get(subcategory, "")
    if sub_name and sub_name not in tags:
        tags.append(sub_name)
    # 大类标签取第一个
    cat_tags = CATEGORY_TAGS.get(category, [])
    if cat_tags and cat_tags[0] not in tags:
        tags.append(cat_tags[0])
    # 文档类型
    if doc_type and doc_type not in tags:
        tags.append(doc_type)
    # 从标题中提取一些关键词（简单启发式）
    keyword_map = {
        "油画": "油画", "水彩": "水彩", "雕塑": "雕塑", "书法": "书法",
        "动画": "动画", "游戏": "游戏设计", "交互": "交互设计",
        "建筑": "建筑学", "时尚": "时尚设计", "摄影": "摄影",
        "策展": "策展", "博物馆": "博物馆", "电影": "电影",
        "舞台": "舞台设计", "声音": "声音设计", "编剧": "编剧",
        "VR": "VR", "AR": "AR", "AI": "AI艺术", "数字": "数字媒体",
    }
    for kw, tag in keyword_map.items():
        if kw in title and tag not in tags:
            tags.append(tag)
            break  # 只加一个关键词标签，避免过多
    # 限制数量
    return tags[:6]


def process_file(filepath: Path) -> bool:
    """处理单个文件，返回是否修改"""
    content = filepath.read_text(encoding="utf-8")
    # 跳过已有 frontmatter 的文件
    if content.strip().startswith("---"):
        return False

    rel_parts = filepath.parts
    # 解析路径
    # 例如: ('01-FineArts', '01-Painting', '专业介绍.md')
    if len(rel_parts) >= 3:
        category = rel_parts[0]
        subcategory = rel_parts[1]
    elif len(rel_parts) == 2:
        category = rel_parts[0]
        subcategory = ""
    else:
        category = ""
        subcategory = ""

    filename = filepath.name
    doc_type = DOC_TYPE_MAP.get(filename, "其他")

    title = extract_title(content)
    if not title:
        title = filename.replace(".md", "")

    ref_schools = extract_ref_schools(content)
    tags = generate_tags(category, subcategory, doc_type, title)

    # 构造 frontmatter
    fm_lines = ["---"]
    fm_lines.append(f'title: "{title}"')
    if category:
        fm_lines.append(f"category: \"{category}\"")
    if subcategory:
        fm_lines.append(f"subcategory: \"{subcategory}\"")
    fm_lines.append(f'doc_type: "{doc_type}"')
    if ref_schools:
        schools_str = ", ".join([f'"{s}"' for s in ref_schools])
        fm_lines.append(f"ref_schools: [{schools_str}]")
    fm_lines.append(f'last_updated: "{datetime.now().strftime("%Y-%m-%d")}"')
    if tags:
        tags_str = ", ".join([f'"{t}"' for t in tags])
        fm_lines.append(f"tags: [{tags_str}]")
    fm_lines.append("---")
    fm_lines.append("")

    new_content = "\n".join(fm_lines) + content
    filepath.write_text(new_content, encoding="utf-8")
    return True


def main():
    root = Path(".")
    md_files = list(root.rglob("*.md"))
    # 排除 .git 目录、根目录管理文件
    exclude_names = {"README.md", "CHANGELOG.md", "CONTRIBUTING.md", ".gitignore"}
    md_files = [
        f for f in md_files
        if ".git" not in f.parts and f.name not in exclude_names and f.parent != root
    ]

    modified = 0
    skipped = 0
    for fp in md_files:
        if process_file(fp):
            modified += 1
        else:
            skipped += 1

    print(f"总计: {len(md_files)} 个文件")
    print(f"已添加 Frontmatter: {modified}")
    print(f"已跳过（已有 Frontmatter）: {skipped}")


if __name__ == "__main__":
    main()
