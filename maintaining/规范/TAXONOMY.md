---
title: 分类法与架构决策 (Taxonomy & Architecture Decisions)
description: "分类法 —— 规范 · 支柱分类原则、决策树与目录结构"
category: "规范 > 分类法"
tags: ["taxonomy", "architecture", "classification"]
last_updated: "2026-08"
cross_refs: []
---
# 分类法与架构决策 (Taxonomy & Architecture Decisions)

> 本文档记录 Peace Lab Database 的分类原则、决策树与架构设计理由。

---

## 六大支柱 + 跨域层分类原则

```mermaid
graph LR
    A["01-智慧传统"] --> A1["传统智慧体系"]
    B["02-心智心理"] --> B1["心理与认知"]
    C["03-生命科学"] --> C1["生命科学"]
    D["04-人文艺术"] --> D1["人文艺术"]
    E["05-实践成长"] --> E1["实践增长"]
    F["06-临床专题"] --> F1["临床聚合层"]
    G["07-行业观察"] --> G1["行业前沿"]
    H["08-跨领域研究"] --> H1["交叉研究"]
```

| 支柱 | 判定标准 | 典型内容 |
|------|----------|----------|
| `01-智慧传统` | 源自古代传承的系统性教导 | 佛教、道家、瑜伽、禅宗、哲学 |
| `02-心智心理` | 现代科学框架下的心理研究与干预 | 临床心理、冥想、疗法、关系心理 |
| `03-生命科学` | 以身体/生物机制为核心 | 神经科学、营养、睡眠、性学 |
| `04-人文艺术` | 审美表达与文化疗愈 | 艺术史、芭蕾、音乐、电影、文学 |
| `05-实践成长` | 可直接执行的技能与方法论 | 超级个体、沟通、写作、讲座 |

---

## 分类决策树

当一个新主题需要归类时：

1. **它是否基于古代传承体系？** → `wiki/01-智慧传统/`
2. **它是否关注心理机制、测评或临床治疗？** → `wiki/02-心智心理/`
3. **它的核心是身体、生物学或医学？** → `wiki/03-生命科学/`
4. **它涉及艺术创作、审美或媒体？** → `wiki/04-人文艺术/`
5. **它是可执行的个人技能或商业实践？** → `wiki/05-实践成长/`

---

## 交叉归属处理

当主题跨越多个支柱时：

- **主体**放在最核心的支柱
- **影子链接**放在其他相关支柱的 INDEX.md 中
- **交叉引用**记录到 `cross-references.md`

### 示例

| 主题 | 主体位置 | 影子链接 |
|------|----------|----------|
| 太极拳 | `wiki/01-智慧传统/太极拳/` | `wiki/03-生命科学/` INDEX 交叉引用 |
| 瑜伽解剖学 | `wiki/01-智慧传统/瑜伽/` | `wiki/03-生命科学/生物学/` 交叉引用 |
| 冥想神经科学 | `wiki/02-心智心理/冥想/` | `wiki/03-生命科学/生物学/脑科学/` 交叉引用 |

---

## psychology/ 子分类逻辑

| 子类 | 判定标准 | 内含专题数 |
|------|----------|------------|
| `基础/` | 理论性、流派性、工具性内容 | 4 |
| `临床/` | 有 DSM/ICD 诊断标准的障碍 | 9 |
| `压力与HPA轴/` | 以 HPA 轴与皮质醇为核心机制 | 3 |
| `发展心理/` | 与生命阶段相关的发展议题 | 3 |
| `社会心理/` | 人际关系与社会群体动力 | 7 |
| `行为心理/` | 以行为模式和成瘾为核心 | 5 |
| `躯体身心/` | 涉及躯体感觉与身体反应 | 5 |
| `selfregulation/` | 自我调节与应对技能 | 5 |
| `应用心理/` | 特定场景（职场、消费等）应用 | 4 |
| `特殊专题/` | 无法归入以上类别的独立专题 | 7 |

---

## 根目录布局

```
peace-lab-database/
├── wiki/                          ← 知识主体：01–06 六大支柱（智慧传统/心智心理/生命科学/人文艺术/实践成长/临床专题）
├── industry/07-行业观察/           ← 行业观察层（App/平台/政策/医学进展等行业动态）
├── research/08-跨领域研究/         ← 跨领域研究层（意识/具身/冥想/整合医学等交叉课题）
├── skills/                        ← Agent Skills（按原支柱路径分模块，INDEX.md 为聚合注册表）
├── career/                        ← 疗愈与文艺职业内容（执业、商业化、职场发展、职业心理学）
├── book/                          ← 书系（七书 + 精力管理 / 公益 / 高性价比人生指南）
├── reference/                     ← 参考材料（学习路径、项目策划、生成数据与 QA 语料）
├── maintaining/                   ← 维护层（规范/、Tools/ 脚本与报告、变更记录）
├── gtm/                           ← GTM 落地页
├── app/Web/                       ← 站点层（docsify 文档站、可视化、品牌资源）
├── playground/                    ← 实验目录（暂空）
├── .github/                       ← CI 工作流
├── AGENTS.md                      ← 面向 Agent 的约定入口
└── README.md / LICENSE / .gitignore
```

> 注：根目录只保留 `README.md`、`AGENTS.md`、`LICENSE` 三个文件与上述分类目录。2026-07 旧布局（docs/、Project/、scripts/、Visualization/ 等）已全部归位；2026-12 重组把 01–08 拆入 `wiki/`、`industry/`、`research/`，并把技能、职业内容、书系、参考材料、维护材料与站点逐层收纳。

### `maintaining/规范/` vs 根目录知识关联层 边界

| 目录 | 职责 | 典型内容 |
|:-----|:-----|:---------|
| `maintaining/规范/` | **项目规范**：面向贡献者的标准文档 | CONTRIBUTING.md, GLOSSARY.md, TAXONOMY.md, DIRECTORY_CONVENTIONS.md, CRISIS_RESOURCES.md |
| `skills/` | **Agent Skills**：技能文档与聚合注册表 | `skills/INDEX.md`、各技能 `*Skill.md` |
| `reference/` | **参考材料**：导航、策划与机器数据 | `学习路径/`、`项目/`、`data/`、`qa-corpus/` |

**原则**：
- 规范类文档 → `maintaining/规范/`
- 学习路径与项目策划 → `reference/`
- Agent Skills → `skills/`，注册表为 `skills/INDEX.md`
- 生成数据与 QA 语料 → `reference/data/`、`reference/qa-corpus/`，由脚本生成，勿手改

---

## 架构变更记录

| 日期 | 变更 | 理由 |
|------|------|------|
| 2026-12-13 | 顶层重组：01–06 → `wiki/`，07 → `industry/`，08 → `research/`；技能 → `skills/`；职业内容 → `career/`；`高性价比人生指南` → `book/`；学习路径与项目 → `reference/`；规范、Tools、报告 → `maintaining/`；Web → `app/Web`；GTM → `gtm/`；新增 `playground/`；根目录仅留 README/AGENTS/LICENSE | 顶层语义分层 |
| 2026-07-30 | `_meta/` 拆分：docs/ 升为顶层 `maintaining/规范/`，learning-paths/ 升为 `reference/学习路径/`，research-topics/ 升格为 `research/08-跨领域研究/`，cross-references.md 与 skills-index.md 移至根目录，topic-maps/ 移除 | 知识关联层扁平化，顶层语义更清晰 |
| 2026-06-01 | `06-topic/` 合并入 `wiki/06-临床专题/`，消除 06- 编号冲突 | 目录审计 P0 |
| 2026-06-01 | `cbt-疗法/` 合并入 `认知行为疗法/`，消除 CBT 重复 | 目录审计 P0 |
| 2026-06-01 | `sufi-冥想/` 合并入 `苏菲冥想/`，消除苏菲冥想重复 | 目录审计 P1 |
| 2026-04-08 | psychology/ 从 51 个平级目录重组为 10 个子分类 | 可维护性极大提升 |
| 2026-04-08 | eye-floaters/ 合并入 floaters/ | 消除重复目录 |
| 2026-04-08 | western-philosophy/western/ 重命名为 practical-philosophy/ | 消除自我嵌套命名 |
| 2026-04-08 | western-philosophy/eastern/ 迁移到 east-asian-philosophy/ | 修正分类归属 |
| 2026-04-08 | parent-dependent-male/ 从 philosophy/ 迁到 psychology/ | 心理学内容归属修正 |
| 2026-04-08 | _krishnamurti/ 合并入 wisdom-traditions/ | 非宗教属性重归类 |
| 2026-04-08 | tai-chi/ 从 religions/ 升格为 01 顶层 | 身心实践独立归属 |

---
*返回根目录 [README.md](../../README.md)*
