# 模板梳理与改进分析报告

> 生成日期：2026-05-09
> 范围：对 `_templates/` 下所有模板及项目中最丰富内容文档的系统分析

---

## 一、模板资产总览

### 1.1 模板文件清单

| 模板文件 | 适用对象 | category |
|---------|---------|----------|
| `person-template.md` | 通用人物档案（基础版） | person |
| `artist-profile-template.md` | 欧美流行/爵士/蓝调艺人 | person |
| `chinese-band-profile-template.md` | 中国摇滚/独立乐队 | person |
| `composer-profile-template.md` | 古典作曲家 | person |
| `conductor-profile-template.md` | 指挥家 | person |
| `edm-artist-profile-template.md` | EDM艺术家/DJ | person |
| `festival-profile-template.md` | 单个音乐节 | event |
| `festival-overview-template.md` | 区域音乐节总览 | event |
| `documentary-profile-template.md` | 音乐纪录片/影片 | documentary |
| `instrument-template.md` | 乐器 | instrument |
| `label-profile-template.md` | 唱片厂牌 | label |
| `theory-template.md` | 音乐理论 | theory |
| `history-template.md` | 音乐史时期/流派 | history |
| `technology-template.md` | 音乐技术 | technology |
| `collection-index-template.md` | 集合索引/README | 依内容 |
| `playlist-template.md` | 播放列表（位于 `_templates/`） | - |

### 1.2 Frontmatter 通用字段

```yaml
---
title: "[中文名]（[English Name]）"
module: "[模块编号-名称]"    # 仅顶层模块
category: "[类型]"           # 见下表
difficulty: "beginner|intermediate|advanced|expert"
prerequisites: []
tags: []
related: []
last_updated: "YYYY-MM-DD"
---
```

### 1.3 category 允许值

| category | 含义 | 典型模块 |
|----------|------|----------|
| `"history"` | 音乐史/历史分析 | 04-Musicology |
| `"person"` | 人物档案 | 04, 06, 08 |
| `"instrument"` | 乐器 | 02-Music-Performance |
| `"theory"` | 音乐理论 | 03-Composition |
| `"technology"` | 音乐技术 | 06-Music-Technology |
| `"event"` | 音乐节/活动 | 04, 07 |
| `"label"` | 唱片厂牌 | 04-Musicology |
| `"documentary"` | 纪录片/影片 | 04-Musicology |
| `"clinical-application"` | 临床应用 | 09-Music-Therapy |

---

## 二、最丰富内容文档（模板改进的标杆）

| 文档 | 路径 | 核心亮点 |
|------|------|---------|
| `anna-netrebko.md` | 02-Music-Performance/01-Vocal/Classical-Singers/ | 声部转型表、乐评视角、渐进聆听路径 |
| `guqin-masterpieces.md` | 02-Music-Performance/03-String-Instruments/04-Chinese-String-Instruments/04-Guqin/ | 关键技法挑战、美学哲学意义、演奏家版本表 |
| `music-for-depression-burnout.md` | 09-Music-Therapy/06-Music-for-Depression-and-Burnout/ | 神经机制表、状态自评、音色心理学、三阶段干预 |
| `Indian-Classical-Music-Overview.md` | 04-Musicology/03-World-Music/ | 宏观比较表、Raga维度表、Gharana体系、Tihai结构 |
| `romanticism.md` | 04-Musicology/02-Western-Music-History/ | 乐队扩张表、艺术歌曲深度、新乐器分析 |
| `yuja-wang.md` | 02-Music-Performance/02-Keyboard-Instruments/01-Piano/Pianists/ | 身体演奏法细节、设备规格、启示警告表 |
| `Classical-Singers/README.md` | 02-Music-Performance/01-Vocal/Classical-Singers/ | 声部分类总表、历史时期导航、专业导读 |

---

## 三、模板主要不足

| 问题类别 | 具体描述 |
|----------|----------|
| **声部/技术特征缺失** | 人物模板缺少专业声部分类、技术演变轨迹 |
| **阶段式结构不足** | 没有"入门→进阶→深度"的渐进式聆听路径 |
| **比较分析表不足** | 缺乏跨流派/跨区域的对比表格 |
| **科学/学术深度不够** | 音乐治疗等模板缺乏神经机制、临床数据支撑 |
| **曲目深度解析缺失** | 好作品没有逐曲/逐录音的深度分析模块 |
| **专业乐评视角缺失** | 缺少同行评价、学术批评、争议分析 |
| **美学哲学维度缺失** | 东方音乐、乐器缺少"美学与哲学意义"章节 |
| **关键技法挑战缺失** | 乐器/作品模板缺少具体技术难点解析 |

---

## 四、改进优先级清单

### P0 - 最高优先级

| 模板 | 改进内容 |
|------|----------|
| `person-template.md` | 增加声部定位与技术特征、乐评视角、推荐聆听顺序（由浅入深）、延伸资源 |
| `artist-profile-template.md` | 增加流派对比表、技术特征深度分析、争议批评模块 |
| `composer-profile-template.md` | 增加核心技术特征详解、重点作品深度分析、历史影响传承 |

### P1 - 高优先级

| 模板 | 改进内容 |
|------|----------|
| `history-template.md` | 增加时代概述的细分社会背景、管弦乐队扩张表、宏观比较分析、代表人物深度 |
| `instrument-template.md` | 增加关键技法挑战、美学与哲学意义、演奏家版本比较 |
| `theory-template.md` | 增加核心概念维度表、详细讲解的子主题结构、常见问题深度解答 |

### P2 - 中优先级

| 模板 | 改进内容 |
|------|----------|
| `conductor-profile-template.md` | 增加指挥风格技术分析（棒法/节奏/音色/动态）、录音版本比较、乐评视角 |
| `festival-profile-template.md` | 增加经济影响分析表、标志性时刻、争议与批评模块 |
| `documentary-profile-template.md` | 增加文化意义评价表、观看建议分层、学术价值评估 |

### P3 - 低优先级

| 模板 | 改进内容 |
|------|----------|
| `label-profile-template.md` | 增加发展史、旗下艺人/厂牌对照、业界影响与评价 |
| `chinese-band-profile-template.md` | 增加本土语境分析、与中国音乐史关联、地方音乐元素 |
| `edm-artist-profile-template.md` | 增加技术制作分析、声响设计详解、舞台呈现 |

---

## 五、规范性要求（已有，需强化执行）

1. **交叉引用格式**：统一使用 blockquote，放在文件末尾
   ```markdown
   > 相关文档：[名称1](path) | [名称2](path)
   ```

2. **标题格式**：
   - 古典/学术类：不编号 `##`
   - EDM/电子音乐类：中文编号 `## 一、`
   - 子编号：`### 3.1`、`### 3.2`

3. **module 字段**：必须使用顶层模块（如 `"04-Musicology"`），不使用子路径

4. **文件命名**：全小写，连字符分隔（如 `miles-davis.md`）

---

## 六、执行记录

| 日期 | 模板 | 改进内容 | 状态 |
|------|------|----------|------|
| 2026-05-09 | person-template.md | 增加声部定位、乐评视角、聆听路径 | 待执行 |
| 2026-05-09 | artist-profile-template.md | 增强技术分析、争议批评 | 待执行 |
| 2026-05-09 | composer-profile-template.md | 核心特征详解、重点作品深度分析 | 待执行 |
| 2026-05-09 | history-template.md | 时代背景、乐队扩张、比较分析 | 待执行 |
| 2026-05-09 | instrument-template.md | 技法挑战、美学哲学意义 | 待执行 |
| 2026-05-09 | theory-template.md | 核心概念维度、FAQ深度 | 待执行 |
| 2026-05-09 | conductor-profile-template.md | 技术分析、版本比较 | 待执行 |
| 2026-05-09 | festival-profile-template.md | 经济影响、争议批评 | 待执行 |
| 2026-05-09 | documentary-profile-template.md | 文化评价、观看分层 | 待执行 |
| 2026-05-09 | label-profile-template.md | 发展史、厂牌对照 | 待执行 |
| 2026-05-09 | chinese-band-profile-template.md | 本土语境关联 | 待执行 |
| 2026-05-09 | edm-artist-profile-template.md | 技术制作、声响设计 | 待执行 |