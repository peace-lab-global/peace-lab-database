#!/usr/bin/env python3
"""
为行数低于 60 的单薄文档补充内容，使其达到基本深度要求。
"""

import re
from pathlib import Path

# 各专业介绍.md 的补充模板（基于 subcategory）
SPECIALTY_FEATURES = {
    "01-Painting": {
        "features": ["工作室制（Studio-based）教学，强调从观察到创作的一体化训练", "定期 Critique 与跨媒介实验工作坊", "与画廊、美术馆建立展览合作机制"],
        "industries": ["职业艺术家与画廊代理", "美术馆策展与学术研究", "艺术教育与文化机构", "艺术治疗与社区艺术项目"],
        "related": [("01-FineArts/04-ChinesePainting/专业介绍.md", "中国画"), ("01-FineArts/02-Sculpture/专业介绍.md", "雕塑"), ("01-FineArts/06-Photography/专业介绍.md", "摄影")]
    },
    "05-Printmaking": {
        "features": ["版种齐全：木版、铜版、石版、丝网版与数字版画", "强调复数性（Multiplicity）与原创性的辩证关系", "与出版、插画、纺织品设计有天然交叉"],
        "industries": ["职业版画家与独立出版", "插画与艺术家书（Artist Book）创作", "丝网印刷与潮流品牌合作", "美术馆与画廊版画策展"],
        "related": [("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("01-FineArts/07-Illustration/专业介绍.md", "插画"), ("02-Design/08-TextileDesign/专业介绍.md", "纺织品设计")]
    },
    "03-Calligraphy": {
        "features": ["碑帖临摹与金石学研究的正统路径", "强调书论、画论与古典美学的交叉研读", "当代书法实验与跨媒介书写探索"],
        "industries": ["书法创作与个展", "文化机构与博物馆研究", "中小学及高校书法教育", "字体设计与品牌书法顾问"],
        "related": [("01-FineArts/04-ChinesePainting/专业介绍.md", "中国画"), ("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("02-Design/01-VisualCommunication/专业介绍.md", "视觉传达设计")]
    },
    "06-Photography": {
        "features": ["胶片与数字双轨并行，强调摄影作为当代艺术的观念表达", "暗房技术与数字后期全流程训练", "摄影书（Photobook）与展览策划实践"],
        "industries": ["当代艺术家与画廊代理", "商业摄影与品牌视觉", "纪实摄影与新闻摄影", "摄影教育、批评与策展"],
        "related": [("06-NewMediaArts/01-PhotographyMedia/专业介绍.md", "摄影媒体"), ("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("04-TheatreFilmTV/05-FilmProduction/专业介绍.md", "影视制作")]
    },
    "08-Ceramics": {
        "features": ["从拉坯、泥板成型到注浆、3D打印陶瓷的全工艺覆盖", "强调材料实验与窑变控制的科学素养", "当代陶艺与装置、雕塑的跨界实践"],
        "industries": ["当代陶艺家与工作室品牌", "工业陶瓷设计与产品开发", "文化遗产修复与博物馆", "艺术教育与国际陶艺驻地"],
        "related": [("01-FineArts/02-Sculpture/专业介绍.md", "雕塑"), ("02-Design/03-ProductDesign/专业介绍.md", "产品设计"), ("02-Design/07-JewelryDesign/专业介绍.md", "珠宝设计")]
    },
    "01-VisualCommunication": {
        "features": ["品牌视觉、信息设计、动态图形与社会创新设计多元方向", "强调设计思维（Design Thinking）与视觉策略的整合", "真实客户项目与竞赛驱动的工作室制教学"],
        "industries": ["品牌设计与咨询公司", "互联网产品 UX/UI 设计", "动态图形与影视包装", "独立设计工作室与自由职业"],
        "related": [("02-Design/05-DigitalMediaArt/专业介绍.md", "数字媒体艺术"), ("01-FineArts/07-Illustration/专业介绍.md", "插画"), ("02-Design/08-TextileDesign/专业介绍.md", "纺织品设计")]
    },
    "02-EnvironmentDesign": {
        "features": ["室内设计、景观设计与建筑改造的交叉训练", "强调空间体验、材料感知与可持续策略", "1:1 实体建造与数字化表达双轨并行"],
        "industries": ["室内设计与软装陈设", "景观设计与城市更新", "展览设计与博物馆空间", "地产开发与文旅策划"],
        "related": [("02-Design/09-Architecture/专业介绍.md", "建筑学"), ("02-Design/03-ProductDesign/专业介绍.md", "产品设计"), ("04-TheatreFilmTV/08-StageDesign/专业介绍.md", "舞台设计")]
    },
    "03-ProductDesign": {
        "features": ["从用户研究、概念草图到原型测试的完整设计流程", "木工、金属、3D 打印与智能产品原型工坊", "强调可持续设计（Sustainable Design）与循环经济"],
        "industries": ["消费电子与智能硬件设计", "家具与家居品牌设计", "交通工具与概念设计", "设计咨询与创新创业"],
        "related": [("02-Design/06-IndustrialDesign/专业介绍.md", "工业设计"), ("02-Design/04-FashionDesign/专业介绍.md", "服装与服饰设计"), ("02-Design/07-JewelryDesign/专业介绍.md", "珠宝设计")]
    },
    "04-ChinesePainting": {
        "features": ["工笔、写意、重彩与当代水墨的多元路径", "强调诗书画印一体的传统文人修养", "写生、临摹与创作的三段式循环"],
        "industries": ["职业画家与画廊代理", "美术馆与拍卖行研究", "文化出版与艺术品鉴定", "中小学及高校国画教育"],
        "related": [("01-FineArts/03-Calligraphy/专业介绍.md", "书法学"), ("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("01-FineArts/05-Printmaking/专业介绍.md", "版画")]
    },
    "07-Illustration": {
        "features": ["手绘、数字绘画与叙事图像的跨媒介训练", "强调图像叙事能力、视觉传达效率与个人风格", "出版、广告、游戏、动画等多领域项目实践"],
        "industries": ["出版插画与儿童绘本", "品牌视觉与广告插画", "游戏概念设计与原画", "独立艺术家与 IP 开发"],
        "related": [("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("02-Design/01-VisualCommunication/专业介绍.md", "视觉传达设计"), ("04-TheatreFilmTV/04-Animation/专业介绍.md", "动画")]
    },
    "02-Sculpture": {
        "features": ["传统泥塑、石雕、铸造与当代装置、数字雕塑的融合", "强调空间关系、材料语言与观念表达", "大型作品制作、公共艺术与跨媒介实验"],
        "industries": ["职业雕塑家与公共艺术家", "美术馆策展与学术研究", "3D 打印与数字制造", "影视特效与游戏资产"],
        "related": [("01-FineArts/01-Painting/专业介绍.md", "绘画"), ("01-FineArts/08-Ceramics/专业介绍.md", "陶瓷"), ("02-Design/03-ProductDesign/专业介绍.md", "产品设计")]
    },
    "03-Dance": {
        "features": ["古典芭蕾、现代舞、民族民间舞与当代舞的全覆盖", "强调身体训练、即兴创作与舞蹈理论的整合", "定期舞台演出、大师班与国际交流工作坊"],
        "industries": ["职业舞者与现代舞团", "舞蹈教育与培训机构", "舞蹈编导与独立创作", "文旅演艺与活动策划"],
        "related": [("03-MusicDance/04-Choreography/专业介绍.md", "舞蹈编导"), ("03-MusicDance/01-MusicPerformance/专业介绍.md", "音乐表演"), ("04-TheatreFilmTV/08-StageDesign/专业介绍.md", "舞台设计")]
    },
    "02-Musicology": {
        "features": ["西方音乐史、民族音乐学与音乐分析的三大支柱", "强调文献研读、田野调查与学术写作", "与表演实践、音乐科技、艺术管理的交叉选修"],
        "industries": ["高校与研究机构教学科研", "音乐出版与评论写作", "音乐节与演出策划", "文化遗产与非遗保护"],
        "related": [("03-MusicDance/01-MusicPerformance/专业介绍.md", "音乐表演"), ("03-MusicDance/05-Composition/专业介绍.md", "作曲"), ("05-ArtTheory/01-ArtHistory/专业介绍.md", "艺术史论")]
    },
    "01-CuratorialStudies": {
        "features": ["策展理论与展览实务的双轨训练", "强调空间叙事、观众研究与公共教育", "与美术馆、画廊、双年展的实习合作"],
        "industries": ["美术馆与画廊策展人", "双年展与艺术博览会策划", "独立策展人与批评写作", "文化机构与艺术基金会"],
        "related": [("09-CuratorialMuseum/02-MuseumStudies/专业介绍.md", "博物馆研究"), ("05-ArtTheory/01-ArtHistory/专业介绍.md", "艺术史论"), ("05-ArtTheory/02-ArtManagement/专业介绍.md", "艺术管理")]
    },
    "02-MuseumStudies": {
        "features": ["藏品管理、展览策划与公共教育的系统训练", "强调博物馆学理论、文化政策与数字化典藏", "实地调研与国内外博物馆实习"],
        "industries": ["国有与私立博物馆运营", "美术馆典藏与学术研究", "文化遗产与考古机构", "艺术咨询与拍卖行"],
        "related": [("09-CuratorialMuseum/01-CuratorialStudies/专业介绍.md", "策展研究"), ("05-ArtTheory/02-ArtManagement/专业介绍.md", "艺术管理"), ("05-ArtTheory/01-ArtHistory/专业介绍.md", "艺术史论")]
    },
    "02-DesignFoundation": {
        "features": ["包豪斯与乌尔姆设计传统的现代转化", "强调视觉判断力、材料实验与概念表达", "为设计学类各专业奠定共同基础"],
        "industries": ["继续攻读视觉传达、产品、环境等设计专业", "独立设计师与创意工作者", "设计教育与研究机构", "文化创业与品牌孵化"],
        "related": [("00-FoundationStudies/01-DrawingFoundation/专业介绍.md", "素描基础"), ("00-FoundationStudies/03-SpatialDynamics/专业介绍.md", "空间动态"), ("02-Design/01-VisualCommunication/专业介绍.md", "视觉传达设计")]
    },
    "05-ArtHistorySurvey": {
        "features": ["全球视野下的艺术史脉络梳理", "强调图像分析、史学方法与批判性写作", "为艺术学理论、策展、纯艺等专业提供史学基础"],
        "industries": ["继续攻读艺术史论、策展研究", "美术馆教育与公共项目", "文化出版与媒体编辑", "艺术品鉴定与拍卖咨询"],
        "related": [("05-ArtTheory/01-ArtHistory/专业介绍.md", "艺术史论"), ("00-FoundationStudies/04-CriticalTheoryIntro/专业介绍.md", "批判理论导论"), ("09-CuratorialMuseum/01-CuratorialStudies/专业介绍.md", "策展研究")]
    },
    "01-ArtAndTechnology": {
        "features": ["编程思维、工程方法与当代艺术实践的深度融合", "物理计算、生成艺术、AI、生物艺术等前沿实验室", "与工程师、科学家、哲学家跨学科协作"],
        "industries": ["新媒体艺术家与数字艺术家", "创意技术专家（Creative Technologist）", "科技公司艺术与体验设计部门", "艺术+科技跨界策展人"],
        "related": [("06-NewMediaArts/04-InteractiveArt/专业介绍.md", "交互艺术"), ("06-NewMediaArts/02-GameDesign/专业介绍.md", "游戏设计"), ("02-Design/05-DigitalMediaArt/专业介绍.md", "数字媒体艺术")]
    },
    "02-SocialPracticeArt": {
        "features": ["以社会议题为驱动的参与式艺术创作", "强调社区协作、田野调查与长期项目", "艺术作为社会变革与公共对话的媒介"],
        "industries": ["独立艺术家与社会实践项目", "非营利艺术机构与社区组织", "国际发展与人道主义项目", "文化政策研究与公共艺术策划"],
        "related": [("08-ArtEducation/01-ArtEducation/专业介绍.md", "艺术教育"), ("02-Design/01-VisualCommunication/专业介绍.md", "视觉传达设计"), ("05-ArtTheory/02-ArtManagement/专业介绍.md", "艺术管理")]
    },
}

# 设计基础理论.md 的补充内容模板
DESIGN_THEORY_APPENDIX = """

## 核心工具与软件清单

| 类别 | 工具 | 用途 |
|------|------|------|
| 二维设计 | Adobe Illustrator, Photoshop, InDesign | 图形、图像、排版 |
| 三维设计 | Rhino, Blender, Fusion 360 | 建模、渲染、原型 |
| 原型制作 | Figma, Sketch, Principle | 界面原型、交互动效 |
| 制造输出 | AutoCAD, VCarve, Cura | 工程制图、CNC、3D打印 |

## 推荐参考书目

1. **《设计心理学》** — Donald Norman（认知与设计原则经典）
2. **《为真实世界设计》** — Victor Papanek（设计伦理与社会责任）
3. **《写给大家看的设计书》** — Robin Williams（版式与视觉层次入门）
4. **《Generative Design》** — Hartmut Bohnacker（生成式设计与参数化）

## 进阶学习路径

- **第一阶段**：掌握基础构成法则与材料特性，完成小型形式研究
- **第二阶段**：引入用户研究与功能约束，进行概念性设计项目
- **第三阶段**：结合数字工具与制造工艺，完成 1:1 原型或完整方案
"""

# 核心技法.md（美术类）补充模板
FINE_ARTS_TECHNIQUE_APPENDIX = """

## 推荐工具与材料清单

| 类别 | 基础材料 | 进阶材料 |
|------|---------|---------|
| 基底 | 画布、木板、宣纸、铜版 | 综合材料、现成品、数字输出 |
| 颜料/媒介 | 油画颜料、丙烯、墨、釉料 | 实验性媒介、感光材料、生物材料 |
| 工具 | 画笔、刻刀、拉坯机、相机 | 激光切割、3D打印、投影设备 |

## 必读书目与参考资料

1. **《艺术与视知觉》** — Rudolf Arnheim（视觉心理学经典）
2. **《艺术的法则》** — Pierre Bourdieu（艺术场域社会学）
3. **《当代艺术家手册》** — 相关媒介技术指南

## 工作室安全与规范

- 熟悉化学品（松节油、酸液、釉料）的安全使用与废弃处理
- 掌握大型设备（窑炉、印刷机、CNC）的操作规程
- 建立材料档案与实验记录习惯
"""

# 核心技法与表演/创作训练类补充模板
PERFORMANCE_TECHNIQUE_APPENDIX = """

## 训练评估标准

| 维度 | 初级 | 中级 | 高级 |
|------|------|------|------|
| 技术精度 | 基本动作规范 | 风格性技法掌握 | 个性化技术语言 |
| 表达深度 | 完成规定内容 | 情感层次丰富 | 观念性表达 |
| 协作能力 | 配合基本排练 | 主动沟通调整 | 领导与编排 |

## 推荐学习资源

- **经典文献**：专业史论与技法理论核心书目
- **影像资料**：大师演出/作品录像、纪录片
- **数字工具**：排练记录、动作捕捉、音频分析软件

## 日常训练规范

1. 每日基础训练不少于 2 小时（基本功、技巧片段、作品研读）
2. 每周至少 1 次小组排练或公开模拟
3. 定期进行录音/录像复盘，建立个人训练档案
4. 积极参加大师班、工作坊与国际交流项目
"""


def append_to_file(filepath: Path, content: str):
    """在文件末尾追加内容"""
    text = filepath.read_text(encoding="utf-8")
    if content.strip() in text:
        return False  # 已存在，避免重复
    filepath.write_text(text.rstrip() + "\n" + content, encoding="utf-8")
    return True


def enrich_professional_intro(filepath: Path, subcategory: str):
    """补充专业介绍.md"""
    info = SPECIALTY_FEATURES.get(subcategory)
    if not info:
        return False
    lines = []
    if info.get("features"):
        lines.append("\n## 专业特色")
        for f in info["features"]:
            lines.append(f"- {f}")
    if info.get("industries"):
        lines.append("\n## 相关行业与领域")
        for i in info["industries"]:
            lines.append(f"- {i}")
    if info.get("related"):
        lines.append("\n## 相关专业")
        for rel_path, rel_name in info["related"]:
            lines.append(f"- [{rel_name}](../../{rel_path}) — 关联方向")
    lines.append("")
    return append_to_file(filepath, "\n".join(lines))


def main():
    root = Path(".")
    md_files = list(root.rglob("*.md"))
    md_files = [f for f in md_files if ".git" not in f.parts and f.parent != root]

    enriched = 0
    skipped = 0

    for fp in md_files:
        lines = fp.read_text(encoding="utf-8").count("\n") + 1
        if lines >= 60:
            continue

        parts = fp.parts
        if len(parts) >= 3:
            subcategory = parts[1]
        elif len(parts) == 2:
            subcategory = ""
        else:
            continue

        fname = fp.name
        modified = False

        if fname == "专业介绍.md":
            modified = enrich_professional_intro(fp, subcategory)
        elif fname == "设计基础理论.md":
            modified = append_to_file(fp, DESIGN_THEORY_APPENDIX)
        elif fname == "核心技法.md":
            modified = append_to_file(fp, FINE_ARTS_TECHNIQUE_APPENDIX)
        elif fname in ("核心技法与表演训练.md", "核心技法与创作训练.md"):
            modified = append_to_file(fp, PERFORMANCE_TECHNIQUE_APPENDIX)

        if modified:
            enriched += 1
        else:
            skipped += 1

    print(f"已补充内容: {enriched} 个文件")
    print(f"跳过（已满足或无需补充）: {skipped} 个文件")


if __name__ == "__main__":
    main()
