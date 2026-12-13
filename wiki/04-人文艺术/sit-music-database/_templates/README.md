# 文档模板库（Document Templates）

本目录包含项目使用的所有内容模板。新建文档时请选择对应模板，确保结构一致性。

## 模板总览

| # | 模板文件 | 适用场景 | `category` 值 | 使用目录 |
|---|---------|---------|---------------|---------|
| 1 | [history-template.md](./history-template.md) | 音乐史时期/流派 | `"history"` | `04-Musicology/02-Western-Music-History/` |
| 2 | [person-template.md](./person-template.md) | 通用人物档案（基础版） | `"person"` | 通用 |
| 3 | [artist-profile-template.md](./artist-profile-template.md) | 西方流行/爵士/蓝调艺人 | `"person"` | `04-Musicology/09-Popular-Music-Studies/` |
| 4 | [chinese-band-profile-template.md](./chinese-band-profile-template.md) | 中国摇滚/独立乐队 | `"person"` | `04-Musicology/14-Rock-and-Metal-Studies/` |
| 5 | [edm-artist-profile-template.md](./edm-artist-profile-template.md) | EDM艺人/DJ | `"person"` | `06-Music-Technology/12-EDM/artists/` |
| 6 | [conductor-profile-template.md](./conductor-profile-template.md) | 指挥家 | `"person"` | `08-Conducting/05-Great-Conductors/` |
| 7 | [composer-profile-template.md](./composer-profile-template.md) | 古典作曲家 | `"person"` | `04-Musicology/02-Western-Music-History/composers/` |
| 8 | [instrument-template.md](./instrument-template.md) | 乐器 | `"instrument"` | `02-Music-Performance/` |
| 9 | [theory-template.md](./theory-template.md) | 音乐理论 | `"theory"` | `03-Composition-and-Music-Theory/` |
| 10 | [technology-template.md](./technology-template.md) | 音乐技术 | `"technology"` | `06-Music-Technology/` |
| 11 | [festival-profile-template.md](./festival-profile-template.md) | 单个音乐节 | `"event"` | `04-Musicology/14-Rock-and-Metal-Studies/` 等 |
| 12 | [festival-overview-template.md](./festival-overview-template.md) | 区域音乐节总览 | `"event"` | `07-Music-Industry-and-Management/07-Music-Festivals/` |
| 13 | [label-profile-template.md](./label-profile-template.md) | 唱片厂牌 | `"label"` | `04-Musicology/09-Popular-Music-Studies/` 等 |
| 14 | [documentary-profile-template.md](./documentary-profile-template.md) | 音乐纪录片/影片 | `"documentary"` | `04-Musicology/14-Rock-and-Metal-Studies/` 等 |
| 15 | [collection-index-template.md](./collection-index-template.md) | 集合索引/README | 依内容而定 | 各子目录的 `README.md` |

另有歌单专用模板：[`playlist-template.md`](./playlist-template.md)

## 规范章节名称

以下为各模板通用的规范章节名称，所有模板必须使用对应名称：

| 用途 | 规范名称 | 适用模板 |
|------|---------|---------|
| Bio/信息表 | `## 基础档案` | artist, person, conductor, label |
| 历史评价 | `## 历史地位与评价` | artist, edm-artist, conductor |
| 聆听指南 | `## 推荐聆听` | 所有人物/历史模板 |
| 古典核心作品 | `## 代表作品` | history, composer, person |
| 流行/摇滚核心作品 | `## 经典专辑` 或 `## 经典专辑/作品` | artist, chinese-band, edm |
| 编年时间线 | `## 历史沿革` | history, festival, label |
| 术语对照 | `## 术语表` | history, instrument, theory |

## 标题格式

| 场景 | 格式 | 示例 |
|------|------|------|
| 古典/学术类 | 不编号 `##` | `## 基础档案`、`## 代表作品` |
| EDM/电子音乐类 | 中文编号 `## 一、` | `## 一、基本信息`、`## 二、历史定位` |
| 章节内子编号 | `### 3.1`、`### 3.2` | `### 3.1 DJ 技术`、`### 3.2 制作技术特征` |

## module 字段规范

`module` 字段**必须使用顶层模块**，不要使用子路径：

| 正确 | 错误 |
|------|------|
| `"04-Musicology"` | ~~`"04-Musicology/02-Western-Music-History"`~~ |
| `"06-Music-Technology"` | ~~`"06-Music-Technology/12-EDM"`~~ |
| `"08-Conducting"` | ~~`"08-Conducting/05-Great-Conductors"`~~ |
| `"03-Composition-and-Music-Theory"` | ~~`"03-Composition-and-Music-Theory/04-Orchestration"`~~ |

## 交叉引用格式

所有模板的交叉引用**统一使用 blockquote 格式**，放在文件末尾：

```markdown
> 相关文档：[名称1](path/to/doc1.md) | [名称2](path/to/doc2.md) | [名称3](path/to/doc3.md)
```

**不要使用** `## 交叉引用` 标题 + 列表格式。

## Frontmatter 规范

建议包含 YAML frontmatter。通用字段参考：

```yaml
---
title: "[中文名]（[English Name]）"   # 双语标题
module: "[模块编号-名称]"              # 所属模块（仅顶层）
category: "[类型]"                     # 见上表 category 列
difficulty: "beginner|intermediate|advanced"
tags: ["tag1", "tag2"]                 # 小写英文 + 中文关键词
related: ["./xxx.md"]                  # 相关文档的相对路径
last_updated: "YYYY-MM-DD"            # 最后更新日期
---
```

### category 允许值

| category | 含义 | 典型模块 |
|----------|------|---------|
| `"history"` | 音乐史/历史分析 | 04-Musicology |
| `"person"` | 人物档案 | 04, 06, 08 |
| `"instrument"` | 乐器 | 02-Music-Performance |
| `"theory"` | 音乐理论 | 03-Composition |
| `"technology"` | 音乐技术 | 06-Music-Technology |
| `"event"` | 音乐节/活动 | 04, 07 |
| `"label"` | 唱片厂牌 | 04-Musicology |
| `"documentary"` | 纪录片/影片 | 04-Musicology |

## 文件命名规范

| 类型 | 命名格式 | 示例 |
|------|---------|------|
| 音乐节 | `festival-{name}.md` 或描述名 | `festival-glastonbury.md`, `montreux-jazz-festival.md` |
| 艺人 | `lowercase-hyphenated.md` | `miles-davis.md`, `the-beatles.md` |
| 厂牌 | `label-{name}.md` 或描述名 | `label-sub-pop.md`, `chess-records.md` |
| 纪录片 | `doc-{name}.md` 或描述名 | `doc-woodstock.md`, `ken-burns-jazz.md` |
| 作曲家 | `firstname-lastname.md` | `johann-sebastian-bach.md` |
| 指挥家 | `firstname-lastname.md` | `herbert-von-karajan.md` |

## 通用章节规范

以下章节在**所有模板**中推荐使用（如适用）：

| 章节 | 说明 | 格式 |
|------|------|------|
| 基础档案/概述 | 关键数据一览表 | 竖排表格 `\| 项目 \| 信息 \|` |
| 历史沿革/生涯 | 按时期分 `###` 子节 | 叙述 + 里程碑表格 |
| 数据速览 | 快速统计摘要 | `\| 指标 \| 数据 \|` |
| 核心作品 | 重要作品列表 | `\| 作品 \| 年份 \| 体裁 \| 意义 \|` |
| 推荐聆听/观看 | 带具体推荐版本的聆听指南 | `\| 作品 \| 推荐版本 \| 聆听要点 \|` |
| 历史地位与评价 | 学术观点与评价 | 含 `### 主要学术观点`、`### 争议与批判` 等子章节 |
| 术语表 | 专业术语对照 | `\| 术语 \| 原语言 \| 含义 \|` |
| 参考文献 | 学术引用 | 列表格式 |
| 乐评人视角 | 专业评价引述 | 引用格式或 `\| 维度 \| 评价 \|` 表格 |
| 交叉引用 | 模块间链接 | `> 相关文档：[名称](path) \| [名称](path)` |

## 写作风格

- **语言**：中文为主，专业术语保留英文/原文（首次出现时括号标注）
- **语气**：对话式但不失专业，避免纯教科书口吻
- **表格**：大量使用表格呈现结构化数据（档案、时间线、对比）
- **交叉引用**：每个文件末尾必须有 `> 相关文档` 区块
- **注释**：不加代码注释 `<!-- -->`，不加 emoji
