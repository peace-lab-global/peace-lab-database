# 更新记录 (Changelog)

---

## 2026-12-13 (顶层重组：wiki / industry / research 分层)

> **规模**: 5,398 文件迁移 / 5,691 重命名 / 25,175 链接改写 / 0 回归
> **留档**: [restructure-2026-12-13/](plans/archive/restructure-2026-12-13/README.md)（映射、脚本与验证记录）

| 变更 | 内容 |
|:-----|:-----|
| 知识主体 | 01–06 → `wiki/`；`07-行业观察` → `industry/`；`08-跨领域研究` → `research/` |
| 技能 | 3 个 `技能/` 目录 + 27 个散落 `*Skill.md` → `skills/`；`skills-index.md` → `skills/INDEX.md` |
| 职业内容 | 16 个目录（执业/商业化/职场发展/职业心理学）→ `career/` |
| 书系 | `高性价比人生指南` → `book/高性价比人生指南` |
| 参考材料 | `学习路径/`、`项目/`、`Tools/data|qa-corpus|output` → `reference/` |
| 维护层 | `规范/`、`Tools/`、`cross-references.md`、`PRODUCT.md` → `maintaining/` |
| 站点 | `Web/` → `app/Web/`；`GTM/` → `gtm/` |
| 根目录 | 仅保留 `README.md`、`AGENTS.md`、`LICENSE`；新增 `playground/` |
| 配套 | 脚本根路径/支柱列表/数据目录适配；`.gitignore`、docsify 配置、两个 CI 工作流更新；`ci_check_links.py` 支持 %-编码；`content_index.json` 重建 |

---

## 2026-07-27 (全库结构治理与优化改进 P1-P7)

> **规模**: 文档 6,395→4,851 / 去重 1,302 / 压平 282 目录 / 修复链接 3,500+ 条
> **报告**: [optimization_acceptance_2026-07-27.md](reports/optimization_acceptance_2026-07-27.md) · **脚本归档**: [scripts/archive/governance-2026-07/](scripts/archive/governance-2026-07/README.md)

| 阶段 | 内容 | 结果 |
|:-----|:-----|:-----|
| P1 去重 | MD5 分组去重，中文命名 keeper，重定向 2,857 条入链 | 完全重复 1,302→0 |
| P2 合并 | 07-Industry → 07-行业观察，INDEX 补齐系列导航 | 编号冲突消除 |
| P3 压平 | 两轮压平 282 个 INDEX+1 碎片目录，同步 1,205 处链接 | 碎片目录仅剩豁免区 |
| P4 错译 | "manifest→显化"规范化：7 删 3 改名 21 引用修复 | 错译文件 10→0 |
| P5 桥接 | 06-临床专题 10 病种 INDEX 新增跨板块关联（44 条） | 目标 100% 校验通过 |
| P6 链接 | 653 条失效链接修复 + INDEX 覆盖度补录 | 23,427 条链接 0 失效，覆盖 100% |
| P7 验收 | 前后对比报告 + 脚本/映射归档 | 见验收报告 |

**遗留**: `07-Industry/`空壳目录（仅剩 gitignored `.qoder/`）待手动删除；建议校验脚本纳入 CI。

---

## 2026-07-08 (Phase 1 执行：临床急救 P0 缺口补全)

> **规模**: 53 个新文档 / ~8,988 行新增内容 / 1 个 INDEX 更新
> **计划**: [Mental_Health_Enhancement_Plan_20260708.md](plans/archive/Mental_Health_Enhancement_Plan_20260708.md) Phase 1

### M1.1 进食障碍 (20 文件 / 3,411 行) `[NEW]`

| 目录 | 文件 |
|:-----|:-----|
| `eating-disorders/` | INDEX.md |
| `diagnosis/` | Eating_Disorders_DSM5_Classification, Anorexia_Nervosa, Bulimia_Nervosa, Binge_Eating_Disorder, ARFID, OSFED |
| `assessment/` | Eating_Disorders_Assessment_Tools, Medical_Complications_Assessment |
| `treatment/` | CBT_E, FBT_Family_Based, IPT, DBT, Pharmacotherapy |
| `special-populations/` | Adolescent, Male, Athletes |
| `cross-pillar/` | Body_Image_Mindfulness, Nutrition_Rehabilitation |
| `skills/` | Eating_Disorder_Assessment_Skill |

### M1.2 人格障碍 (15 文件 / 1,577 行) `[NEW]`

| 目录 | 文件 |
|:-----|:-----|
| `personality-disorders/` | INDEX.md |
| `foundations/` | Personality_Disorders_DSM5_Overview, Dimensional_Model_Alternative |
| `cluster-b/` | Borderline, Narcissistic, Antisocial, Histrionic |
| `cluster-c/` | Avoidant, Dependent |
| `treatment/` | DBT_Borderline_Complete, Schema_Therapy, MBT, TFP, STEPPS |
| `skills/` | Personality_Disorder_Assessment_Skill |

### M1.3 创伤-PTSD 扩展 (+10 文件, 总 19 文件 / 2,173 行)

| 目录 | 新增文件 |
|:-----|:---------|
| `diagnosis/` | Complex_PTSD_ICD11, Developmental_Trauma_Disorder |
| `therapy/` | Prolonged_Exposure, Cognitive_Processing, EMDR_Trauma_Protocol, Somatic_Experiencing |
| `special-topics/` | Trauma_Informed_Care, Childhood_Trauma_Adult_Sequelae, Moral_Injury |
| `skills/` | Trauma_Assessment_Advanced_Skill |

### M1.4 成瘾障碍扩展 (+8 文件, 总 17 文件 / 1,827 行)

| 目录 | 新增文件 |
|:-----|:---------|
| `diagnosis/` | Behavioral_Addiction_Overview, Gambling_Disorder, Gaming_Disorder, Social_Media_Addiction |
| `therapy/` | Motivational_Interviewing, Contingency_Management |
| `recovery/` | Relapse_Prevention_Model, Harm_Reduction_Approach |

### INDEX 更新

- `06-Clinical-Topics/INDEX.md`: 新增进食障碍/人格障碍条目，更新创伤/成瘾文档计数

---

## 2026-07-08 (心智健康内容体系增强计划制定)

> **规模**: 1 个计划文件 / 606 行
> **文件**: [Mental_Health_Enhancement_Plan_20260708.md](plans/archive/Mental_Health_Enhancement_Plan_20260708.md)

### 新增心智健康内容体系增强执行计划

- **背景**: 基于对六大支柱 INDEX 文件的心智健康维度全面审查
- **评估结论**: 知识库整体评级 A-，在进食障碍、人格障碍、DBT/ACT/EMDR 疗法、冥想安全、围产期心理、儿童青少年临床等领域存在显著缺口
- **计划规模**: ~120-150 新文档 / ~60,000-80,000 行内容
- **执行周期**: 2026-Q3 至 2027-Q3（四阶段）
  - **Phase 1** (1-3月): 临床急救 — 进食障碍(20篇)、人格障碍(15篇)、创伤扩展(10篇)、成瘾扩展(8篇)
  - **Phase 2** (3-6月): 疗法补全 — DBT(7篇)、ACT(7篇)、EMDR(5篇)、家庭治疗(6篇)、团体治疗(4篇)、其他(4篇)
  - **Phase 3** (6-12月): 交叉深化 — 围产期(7篇)、儿童青少年(9篇)、冥想安全(6篇)、数字心理健康(4篇)、其他交叉(8篇)
  - **Phase 4** (12-15月): 精细打磨 — 目录重组、INDEX 更新、Agent Skills 扩展(7个)、质量审计

---

## 2026-04-13 (止观禅定专业内容体系建设)

> **规模**: 9 个新文件 + 3 个索引更新 / ~2,800+ 行新增内容
> **目录**: `02-Mind-Psychology/meditation/traditions/buddhist/samatha-vipassana/`

### 新建止观禅定专项子目录 (9 文件 / ~2,742 行)

| 文件 | 行数 | 内容主题 |
|------|------|---------|
| `Samatha_Vipassana_Theory.md` | 440 | 理论基础：哲学根基（缘起性空/四圣谛/三法印）、业处论、禅支论、四念处、十六观智、止观关系五种见解、五语术语对照、阿毗达摩心理学 |
| `Dhyana_Samadhi_System.md` | 369 | 禅定体系：Dhyana/Samadhi词源演变、四禅八定深度解析、九次第定、灭尽定、六大传承对比（印度瑜伽/上座部/天台/藏传/禅宗/道家） |
| `Samatha_Vipassana_History.md` | 316 | 历史发展：佛陀教法→部派分化→南传三线→中国本土化→藏传体系→近现代内观运动、大事年表（BCE 6C至今）、30+人物小传 |
| `Practice_Guide_Beginner.md` | 316 | 初学者手册：入出息念分步教学、身体扫描、经行入门、五盖对治、15/30/60分钟方案、20+FAQ |
| `Practice_Guide_Intermediate.md` | 319 | 进阶手册：近行定→安止定、禅相处理、四念处系统修习、七觉支、密集禅修（7/10/30日）、止观交替修法 |
| `Practice_Guide_Advanced.md` | 283 | 高阶手册：四禅八定实修进退、十六观智实修指引、灭尽定、纯观乘vs止观乘、禅修教师培养、高阶风险对治 |
| `Neuroscience_Research.md` | 329 | 神经科学：EEG/fMRI研究、结构脑变化、表观遗传学、剂量-效应关系、关键实验室、50+论文索引 |
| `Modern_Psychology_Integration.md` | 345 | 现代心理学：CBT/MBCT/MBSR/DBT/ACT/CFT整合、创伤治疗、循证临床应用、禅修禁忌症、5个临床案例 |
| `INDEX.md` | 97 | 子目录总索引、三条学习路径导航（初学者/研究者/临床工作者）、交叉引用 |

### 索引与交叉引用更新 (3 文件)

- **`02-Mind-Psychology/meditation/INDEX.md`**: 在"特定传统"表新增 samatha-vipassana/ 条目，"快速导航"添加止观禅定学习路线，文件总数/子目录数更新
- **`01-Wisdom-Traditions/religions/buddhism/INDEX.md`**: "止观禅修专题"新增止观禅定专项知识库交叉引用（含5个核心文件直达链接）
- **`01-Wisdom-Traditions/religions/buddhism/meditation/Buddhism_Samatha_Vipassana.md`**: 交叉引用表新增8条指向全部新建文件的链接

### 各文件版本记录

- 全部 9 个新建文件末尾均添加 `## 文档版本记录 (Version History)` 标准化版本表，记录 v1.0 创建信息

---

## 2026-04-09 (五大支柱系统性增强计划 — ✅ 全部完成)

> **规模**: 4 阶段 / 31 模块 / ~151 文件 / ~27,500+ 行新增内容，覆盖全部 5 大支柱。
> **计划文件**: [Five_Pillars_Systematic_Enhancement_Plan.md](plans/archive/Five_Pillars_Systematic_Enhancement_Plan.md)
> **贡献者**: AI | **执行周期**: 2026-04-09 单日完成

### Phase 1 — 03-Bio & 04-Arts 系统性补强 (34 文件 / ~6,791 行)

| 模块 | 目录 | 新增文件 | 核心内容 |
|------|------|---------|---------|
| 1.1 运动科学与健身 | `03-Bio-Science/biology/exercise-science/` | 7+INDEX | 运动处方/FITT/力量训练/有氧HIIT/运动与心理健康/临床处方/FMS筛查/恢复再生 |
| 1.2 免疫系统与炎症 | `03-Bio-Science/biology/immune-inflammation/` | 5+INDEX | 免疫总览/慢性炎症/心理神经免疫学/抗炎生活方式/自身免疫心理 |
| 1.3 衰老与长寿科学 | `03-Bio-Science/biology/aging-longevity/` | 5+INDEX | 衰老九标志/蓝区/端粒/表观遗传/NAD+/mTOR/热量限制/认知衰老 |
| 1.4 书法疗愈 | `04-Humanities-Arts/arts/calligraphy-therapy/` | 4+INDEX | 书法疗愈总览/神经科学/临床应用/正念书写 |
| 1.5 摄影疗愈 | `04-Humanities-Arts/arts/photography-therapy/` | 4+INDEX | PhotoTherapy五技术/自我探索/临床实践/正念观看 |
| 1.6 戏剧疗愈与心理剧 | `04-Humanities-Arts/arts/drama-therapy/` | 5+INDEX | Moreno心理剧/替身镜映/临床应用/一人一故事/培训认证 |

### Phase 2 — 02-Mind & 05-Praxis 核心缺口 (21 文件 / ~4,199 行)

| 模块 | 目录 | 新增文件 | 核心内容 |
|------|------|---------|---------|
| 2.1 人格心理学 | `02-Mind-Psychology/psychology/foundations/personality/` | 7+INDEX | 大五/MBTI/九型/暗黑三联征/测评工具/人格发展 |
| 2.2 财务素养与个人理财 | `05-Praxis-Growth/personal-development/financial-literacy/` | 5+INDEX | 财商/个人理财/投资心理/FIRE运动/金钱信念 |
| 2.3 学习方法论与元学习 | `05-Praxis-Growth/personal-development/meta-learning/` | 6+INDEX | 认知负荷/刻意练习/间隔重复/费曼技巧/快速阅读/学习迁移 |

### Phase 3 — 跨支柱中等缺口补全 (~57 文件 / ~11,000+ 行)

| 模块 | 目录 | 新增文件 | 核心内容 |
|------|------|---------|---------|
| 3.1 太极拳体系扩充 | `01-Wisdom-Traditions/tai-chi/` | 6+INDEX更新 | 太极总览/五大流派/基本功法/神经科学循证/临床应用/气功整合 |
| 3.2 儿童发展心理学 | `02-Mind-Psychology/psychology/developmental/child-development/` | 5+INDEX | 儿童发展/依恋理论/情绪调节/游戏治疗/创伤韧性 |
| 3.3 老年心理学 | `02-Mind-Psychology/psychology/developmental/aging-psychology/` | 4+INDEX | 成功老化/SOC/认知衰退/情绪健康/退休适应 |
| 3.4 肠道微生物组 | `03-Bio-Science/biology/gut-microbiome/` | 4+INDEX | 菌群多样性/肠-脑轴/肠道与心理/饮食干预 |
| 3.5 心血管健康 | `03-Bio-Science/biology/cardiovascular/` | 4+INDEX | 心血管总览/HRV/A型行为/运动营养处方 |
| 3.6 男性健康 | `03-Bio-Science/biology/mens-health/` | 4+INDEX | 男性健康/睾酮/前列腺/男性心理健康 |
| 3.7 女性生理健康 | `03-Bio-Science/biology/womens-health/` | 4+INDEX | 女性健康/月经周期/生育力/围绝经期 |
| 3.8 园艺疗愈 | `04-Humanities-Arts/arts/horticultural-therapy/` | 3+INDEX | AHTA标准/临床应用/疗愈花园设计 |
| 3.9 陶艺与手工疗愈 | `04-Humanities-Arts/arts/craft-therapy/` | 3+INDEX | 手工疗愈/陶艺黏土/纺织编织 |
| 3.10 职业规划与转型 | `05-Praxis-Growth/personal-development/career-planning/` | 3+INDEX | Holland/Super理论/职业转型/Ikigai生命设计 |
| 3.11 决策框架 | `05-Praxis-Growth/personal-development/decision-making/` | 3+INDEX | 双系统理论/认知偏差矫正/决策疲劳 |

### Phase 4 — 精细化完善与边缘领域 (~39 文件 / ~5,500+ 行)

| 模块 | 目录 | 新增文件 | 核心内容 |
|------|------|---------|---------|
| 4.1 印度教/吠檀多 | `01-Wisdom-Traditions/philosophy/south-asian/india/vedanta/` | 3+INDEX | 不二论/限定不二论/薄伽梵歌/奥义书 |
| 4.2 犹太神秘主义 | `01-Wisdom-Traditions/religions/wisdom-traditions/` | 1 | 卡巴拉/生命之树/灵性心理学 |
| 4.3 东亚书道/茶道 | `01-Wisdom-Traditions/religions/wisdom-traditions/` | 2 | 东亚书道/书法禅/茶道疗愈/正念茶禅 |
| 4.4 教育心理学 | `02-Mind-Psychology/psychology/applied/educational-psychology/` | 3+INDEX | 学习动机/教学设计心理/学生心理健康 |
| 4.5 梦的心理学 | `02-Mind-Psychology/psychology/special-topics/dream-psychology/` | 3+INDEX | Freud/Jung释梦/清醒梦/MILD/WILD/噩梦治疗/IRT |
| 4.6 疼痛科学 | `03-Bio-Science/biology/pain-science/` | 3+INDEX | IASP定义/门控理论/疼痛矩阵/CBT/ACT/正念/身心方法 |
| 4.7 建筑空间疗愈 | `04-Humanities-Arts/arts/space-healing/` | 2+INDEX | 环境心理学/亲生物设计/Ulrich理论/家居办公设计 |
| 4.8 播客有声内容 | `04-Humanities-Arts/media/podcast/` | 2+INDEX | 播客心理功能/有声内容/播客创作指南 |
| 4.9 社交资本 | `05-Praxis-Growth/personal-development/social-capital/` | 2+INDEX | Bourdieu/Putnam/弱关系/结构洞/邓巴数/关系管理 |
| 4.10 谈判技能 | `05-Praxis-Growth/communication/negotiation/` | 2+INDEX | 哈佛谈判术/BATNA/FBI谈判学/跨文化谈判 |
| 4.11 情商应用 | `05-Praxis-Growth/personal-development/emotional-intelligence/` | 3+INDEX | Mayer-Salovey/Goleman/Bar-On/情绪调节/领导力EQ |

### 收尾整合

- 更新全部 5 大支柱 INDEX.md 索引文件，纳入所有新增模块与文档链接
- 计划文件标记为 ✅ 已全部完成

### 汇总统计

| 指标 | Phase 1 | Phase 2 | Phase 3 | Phase 4 | **合计** |
|------|---------|---------|---------|---------|---------|
| 新增模块 | 6 | 3 | 11 | 11 | **31** |
| 新增文件 | 34 | 21 | ~57 | ~39 | **~151** |
| 新增行数 | ~6,791 | ~4,199 | ~11,000+ | ~5,500+ | **~27,500+** |
| INDEX更新 | 8 | 6 | 14 | 12 | **~40** |

### 各支柱评级变化

| 支柱 | 增强前 | 增强后 | 主要增强方向 |
|------|--------|--------|-------------|
| `01-Wisdom-Traditions` | A | A+ | 太极拳体系扩充、吠檀多/卡巴拉/书道/茶道 |
| `02-Mind-Psychology` | A | A+ | 人格心理学、儿童/老年发展、教育心理、梦心理学 |
| `03-Bio-Science` | B- | A- | 运动科学、免疫炎症、衰老长寿、肠道微生物、心血管、性别健康、疼痛科学 |
| `04-Humanities-Arts` | B- | B+ | 书法/摄影/戏剧/园艺/陶艺疗愈、空间疗愈、播客 |
| `05-Praxis-Growth` | B+ | A- | 财务素养、元学习、职业规划、决策框架、社交资本、谈判、情商 |

---

## 2026-04-09

> 本次为全库最大规模单日更新之一，涵盖428个新增文件、383个文件路径迁移、98个文件内容升级，横跨全部5大支柱。

1. **全库心理学模块结构化重构**: 对心理学(psychology)体系进行全面架构重组，建立applied(应用)、behavioral(行为)、clinical(临床)、developmental(发展)、foundations(基础)、self-regulation(自我调节)、social(社会)、somatic-body(躯体)、special-topics(专题)、stress-hpa(压力)十大子模块。涉及383个文件的路径迁移与重新组织。哲学目录同步调整，将东方哲学移至east-asian-philosophy/，西方实用哲学独立至practical-philosophy/，太极拳从religions迁移至独立目录。
2. **TED演讲知识体系大规模构建**: 在05-Praxis-Growth/talks下新建ted-talks目录，系统构建TED演讲分析框架。涵盖健康医学、心理学神经科学、社会政治议题、创伤概览、媒体心理学、政治哲学等17个心理学细分领域，以及诊断技术、数字健康、教育创新、环境科学、流行病学、循证医学、未来研究、免疫学、领导力管理、神经技术、可持续发展、太空技术等50+知识框架文档，共81份专业文档。
3. **一席(YiXi)演讲知识体系大规模构建**: 新建yixi-talks目录，系统构建一席演讲内容分析体系。涵盖AI社会影响、青少年心理学、注意力科学、商业创业、文明对话、数字素养、发展经济学、教育认知科学、精准医学、神经科学、积极心理学、睡眠医学、合成生物学、中医现代化等70+领域主题，含观看指南与质量审计报告，共73份专业文档。
4. **跨学科知识框架专题**: 新建framework目录，构建AI基础、美学理论、商业伦理、气候变化适应、创意产业、文化遗产、数字经济、生态文明、创业心理学、创新管理、领导力发展、学习科学、组织学习、公共政策、社会理论、可持续发展、技术伦理等21份跨学科知识框架文档。
5. **冥想大师传承体系构建**: 新建冥想大师(masters)体系，收录32位冥想大师传记与教学分析。涵盖古代佛教(慧能/达摩/道元/阿姜查/密勒日巴/智者大师)、中国(蒋维乔/净慧/圣严/虚云)、当代灵性(阿迪亚香提/托利/塔拉·布拉赫/一行禅师)、印度(马赫西/尼萨格达塔/拉马纳)、藏传(创巴仁波切/达赖喇嘛/明就仁波切/索甲仁波切)、西方先驱(康菲尔德/卡巴金/戈德斯坦/葛印卡/萨尔兹伯格/新泽恩·扬)、行业领袖(普迪科姆/丹·哈里斯/塔梅兹/萨姆·哈里斯)。另新增冥想商业4份文档及纪录片指南。
6. **瑜伽知识体系大扩充**: 新增伦理与商业、术语大全、梵咒唱诵、冥想禅那、心理健康临床、现代流派、神经科学研究、营养生活方式、哲学学派深入、静修工作坊设计、清洁法、特定人群、中医整合、技术数字化、女性健康等15份文档。新建体式库(asana-library)含12个体式类别，商业(career-business)含7份文档，大师(masters)体系含28位瑜伽大师传记，培训(practitioner-training)含7份文档，安全(safety)含3份文档，纪录片指南1份。
7. **佛教哲学深化 (中观+唯识)**: 新增龙树著作研究、归谬论传统、唯识认识论、百法明门论、中观唯识对话等5份专业文档，新增《法华经》深度解读，并升级中观哲学、唯识哲学、天台止观、止观禅修、熏习理论等核心文档。
8. **新增严重精神疾病专题**: 新增严重精神疾病概览，以及精神分裂症、分裂情感障碍、妄想障碍、癫痫性精神病、智力障碍精神病5个专病子目录，每病含概览/自评/治疗，共22份专业文档。
9. **新增仇恨心理学专题 (Hatred Psychology)**: 新建hatred目录，涵盖概览、理论框架、病因机制、临床评估、干预技术、文化历史、社会政治等7个维度，共8份专业文档。
10. **新增乡村心理学专题 (Rural Psychology)**: 新建rural-psychology目录，涵盖乡村心理学概览、文化心理、留守心理、精神卫生流行病学、精神卫生服务、心理应激源、自杀预防、城镇化心理，共8份专业文档。
11. **新增贫困与苦难心理学专题**: 新建poverty-suffering目录，涵盖概览、贫困心理健康影响、认知行为影响、干预策略、苦难意义转化，共5份专业文档。
12. **新增自信心体系**: 新建self-confidence目录，涵盖自信心概览、发展与损伤、建设实践、特殊议题，共4份专业文档。
13. **婚姻冲突体系深化 + 离婚心理学**: 新增愤怒管理、冲突神经科学、财务冲突、宽恕修复、婆媳/原生家庭冲突、心理健康共病、正念冲突干预、育儿冲突、被动攻击、权力控制、冷暴力等11份婚姻冲突专题。新建离婚心理学(divorce-psychology)子体系，含离婚决策心理学、离婚对儿童影响、儿童支持干预、共同养育沟通、家庭重建，共5份文档。
14. **出轨专题体系扩展**: 新增被出轨方创伤、慢性出轨、数字出轨、出轨后婚姻修复、出轨预防评估、出轨类型与成因、开放关系边界、出轨后决策、出轨方成长路径等9份专题文档。
15. **心理学基础模块扩展**: 新增海马体功能研究、认知分析疗法(CAT)、MDMA辅助疗法、叙事疗法、焦点解决短期疗法、镜像神经元研究、神经内分泌学、神经递质研究、OCD治疗、人格障碍治疗、社交焦虑治疗等12份文档。另新增心理学术语词典体系、积极心理学(概览/应用实践)、精神病理学图谱。
16. **自我调节技能体系构建**: 整合容纳技术(containment)、接地技术(grounding)、自我安抚(self-soothing)、自我关怀(self-compassion)四大自我调节技能子目录体系。
17. **性学研究扩展**: 新增性偏好障碍5个类型文档(身体美学恋物/知识权威恋物/医疗制服恋物/恋童障碍/制服恋物)、权威崇拜发展基础、教育心理学、审美心理学，共8份文档。
18. **文学体系扩展**: 新建美国现代文学作家体系(卡森·麦卡勒斯分析)，新增中国当代文学《慢船去中国》《接骨师之女》深度解读(各含书评/思想分析)。
19. **课程笔记扩展**: 新增能量瑜伽、直接觉知冥想、家庭冥想、冥想导师商业化等4份课程笔记。
20. **项目基础设施全面升级**: 更新CONTRIBUTING.md贡献指南、GLOSSARY.md全局术语表、TAXONOMY.md分类法、LICENSE许可证等基础文件。升级Web文档侧边栏、交叉引用索引、学习路径(初学者冥想/创伤疗愈)、工具链(链接检查器/修复器/质量检查器)。修复孤独感研究框架、飞蚊症文档、TED/YiXi质量报告等内容。

---

## 2026-04-06

1. **新增佛教禅修经典专题**: 新增安般守意经、摩诃止观、六妙门、密续瑜伽、禅修方法论等5份禅修核心经典文档。
2. **新增易经专题 (Yi Jing)**: 在东亚哲学-中国目录下新建易经专题，包含易经核心内容与易传系统解读，共2份专业文档。
3. **新增印度经典专题**: 新增数论派(Samkhya)目录索引、奥义书(Upanishads)全面解读、帕坦伽利瑜伽经(Yoga Sutras)深度解析，共3份专业文档。
4. **新增道家经典原典系列**: 新增道德经、庄子、列子三部道家核心经典的系统解读文档。
5. **新增法家经典原典系列**: 新增韩非子、商君书两部法家核心著作的系统解读文档。
6. **新增中医经典原典系列**: 新增黄帝内经素问、灵枢、伤寒论、金匮要略四部中医经典的系统解读文档。
7. **新增现代中国文学专题 (12部长篇)**: 系统构建12部经典文学作品的深度解读体系，每部作品含书评、思想分析、多维度专题解读。涵盖：《活着》（余华）、《红高粱》（莫言）、《白鹿原》（陈忠实）、《平凡的世界》（路遥）、《围城》（钱锺书）、《人生》（路遥）、《背叛》、《边城》（沈从文）、《许三观卖血记》（余华）、《天局》、《遥远的救世主》、《额尔古纳河右岸》（迟子建），共70余份文档。

---

## 2026-04-05

1. **冥想知识体系大规模升级**: 对整个冥想(meditation)知识体系进行全面扩充与重构，涵盖以下子模块：
   - **冥想概览**: 升级儿童青少年冥想、冥想与睡眠、脑科学基础、临床应用、心智管理、神经科学机制、哲学基础、实践者Q&A、运动冥想、TM研究证据、内观修行指南等11份文档
   - **中国冥想传统**: 新建中国冥想概览、静坐实践、中医冥想、本土化挑战等5份文档
   - **引导冥想脚本**: 新增身体扫描、慈心冥想、正念呼吸、特殊场景引导脚本等5份文档
   - **MBSR正念减压**: 新增评估工具、课程概览、八周课程详解等4份文档
   - **修行者培训**: 新增评估进阶、认证比较、伦理标准、教学方法论、培训概览等6份文档
   - **安全与危机**: 新增不良反应识别、危机应对协议等5份文档
   - **直接认知**: 新增直接认知与正念比较等专题文档
   - **冥想商业**: 新增商业模式、职业路径、数字产业等3份文档
2. **新增佛教经典系统 (Buddhist Canon)**: 新增佛教典籍体系总览、佛教历史时间线，以及14部核心经典深度解读：心经、金刚经、坛经、楞严经、地藏经、弥陀经、药师经、大悲咒、维摩经、净土五经、普贤行愿品、阿含经、阿毗达磨论、密续等，共16份专业文档。
3. **新增唯识-阳明心学比较专题**: 在融合思想(syncretism)目录下新增唯识学与王阳明心学的跨传统比较研究文档。
4. **工具与文档系统全面升级**: 知识库浏览器、内容索引构建器、质量检查器、文档模板、使用指南等工具链全面优化。

---

## 2026-04-01 ~ 04-02

1. **新增职场表达与生存专题 (Workplace Expression)**: 在05-Praxis-Growth下新建workplace-expression目录，构建系统化的职场沟通与权益保护知识体系，涵盖：
   - **日常沟通**: 向上汇报模板、邮件/微信/会议纪要模板、跨部门冲突化解、高压会议手册
   - **向上管理**: 向上管理概览与专业框架、管理者沟通风格画像系统、越级汇报与HR升级策略
   - **绩效与职业**: Offer谈判与加薪模板、绩效反馈模板、PIP应对指南与周报模板
   - **职场PUA与霸凌防护**: 职场语言暴力PUA知识库、心理学分析、社会学视角、法律参考、干预与恢复、案例库、应对方法论、分类体系(含JSON)，反PUA领导力指南
   - **风险管控与离职保护**: 背景调查风险管控、霸凌歧视证据与投诉指南、投诉邮件与仲裁模板、异常案例管理系统、高风险敏感语言库、高风险对话话术、裁员与离职谈判、离职前风险保护清单
   - **管理者自查**: 管理者情绪自查工具
   共30余份专业文档与数据文件。
2. **有效沟通实践更新**: 更新05-Praxis-Growth下有效沟通实践文档内容。
3. **知识库浏览器工具优化**: 更新知识库浏览器前端(HTML/CSS/JS)与内容索引构建器(Python)。

---

## 2026-03-05

1. **新增音乐播放列表专题**: 在04-Humanities-Arts音乐目录下新建playlists子目录，新增深夜独处(Late Night Solitude)主题歌单，共2份文档。

---

## 2026-03-02

1. **新增沟通技能体系 (Communication Skills)**: 在05-Praxis-Growth下新建communication目录，包含4大专题：高效沟通（沟通模型、NVC、职场策略）、结构化表达（金字塔原理、MECE、SCQA）、让对方没有防御的沟通（Gottman四骑士、柔性启动、安全对话空间）、教练式聆听及提问（ICF三层次聆听、强力提问、GROW模型），共5份专业文档。
2. **新增心力成长专题 (Mental Resilience)**: 心理韧性四维模型、Clough 4C模型、成长型思维、逆商AQ、压力免疫训练与东方心力修炼，共1份专业文档。
3. **新增稳定内核专题 (Stable Inner Core)**: Bowen自我分化理论、ACT六大核心过程、价值观明晰工程、认知免疫系统、迷走神经调节与东方"不动心"智慧，共1份专业文档。
4. **新增恢复身心能量专题 (Energy Restoration)**: Jim Loehr四维能量模型、战略性小憩、注意力恢复理论(ART)、数字排毒、敬畏体验与中医气血双补，共1份专业文档。
5. **新增内经养生专题 (Neijing Yangsheng)**: 在01-Wisdom-Traditions下新建tcm-neijing目录，涵盖上古天真论纲领、四气调神、五脏养生、子午流注、九种体质辨识、八段锦/五禽戏导引术，共2份专业文档。
6. **新增情感银行专题 (Emotional Bank Account)**: Covey六大存款行为、Gottman 5:1黄金比例与情感出价、依恋视角存款偏好、亲密/亲子/职场情感账户建设，共1份专业文档。
7. **新增父母如何更懂孩子专题 (Understanding Children)**: Piaget/Erikson/Vygotsky发展理论、依恋类型、行为冰山模型、Gottman情绪教练、Adler正向教养、P.E.T.父母效能训练，共1份专业文档。
8. **新增办公椅肩颈放松专题 (Office Neck-Shoulder)**: Janda上交叉综合征、人体工程学、8个座位放松动作、筋膜释放与中医穴位保健，共1份专业文档。
9. **新增办公室眼部放松专题 (Office Eye Relaxation)**: 数字眼疲劳机制、20-20-20法则、Bates掌心温热法、眼球运动操与中医明目食疗，共1份专业文档。
10. **新增睡前拉伸放松专题 (Pre-Sleep Stretching)**: 副交感神经激活、11个完整拉伸序列、修复性瑜伽整合、Jacobson渐进性肌肉放松，共1份专业文档。
11. **新增艺术疗法专题 (Art Therapy)**: 在04-Humanities-Arts下新建arts-therapy目录，涵盖艺术疗法概览、临床整合、技术与媒介、术语与理论，共4份核心专业文档。
12. **新增20位演员专业分析档案**: 系统构建国际影坛20位标杆演员的专业分析，包括梅丽尔·斯特里普、罗伯特·德尼罗、凯特·布兰切特、汤姆·汉克斯、妮可·基德曼、杰克·尼科尔森、丹泽尔·华盛顿、查理兹·塞隆、莱昂纳多·迪卡普里奥、凯特·温斯莱特、弗兰西斯·麦克多蒙德、华金·菲尼克斯、蒂尔达·斯温顿、亚当·德赖弗、西尔莎·罗南、蒂莫西·柴勒梅德、奥斯卡·伊萨克、罗素·克劳、安东尼·霍普金斯、卢皮塔·尼永奥，共20份文档。
13. **新增古典音乐疗法扩展**: 新增勃拉姆斯、肖邦、舒伯特、瓦格纳四位作曲家的音乐疗法专题文档。
14. **新增钢琴家音乐疗法**: 新增玛尔塔·阿格里奇、王羽佳两位钢琴家的音乐疗法应用文档。
15. **媒体疗法内容重构**: 升级媒体疗法概览、临床应用、安全伦理等核心文档。

---

## 2026-03-01

1. **加强孤独感研究专题**: 新增孤独感来源与病因学（依恋模式、认知图式、社会结构、生命周期、数字时代六维来源模型）、孤独感缓释与自助策略（即时急救技术、认知缓释、行为阶梯、独处转化、意义重构），共2份专业文档。
2. **加强婚后孤独专题**: 新增婚后孤独感来源与形成机制（婚姻生命周期、追逃循环、性亲密断裂、中国婚姻语境特殊来源）、婚后孤独缓释策略（沟通修复、情感连接重建、育儿期/空巢期专项方案），共2份专业文档。
3. **新增延长断食专题 (Extended Fasting)**: 系统化的24/48/72小时断食与液断完整指南，涵盖代谢时间线、安全协议、复食方案与特殊人群指南，共4份专业文档。
4. **加强失眠与睡眠专题**: 新增入睡困难专题（过度警觉机制、认知模型、CBT-I专项技术、中医辨证分型）、睡眠意愿低与睡眠拖延专题（报复性睡前拖延、自我调节理论、多巴胺奖赏机制分析）、失眠自我评估与筛查指南（ISI/PSQI量表、睡眠日记模板、中国就诊指南），共3份专业文档。
5. **加强双相情感障碍专题**: 新增双相障碍自我评估与筛查指南,涵盖MDQ心境障碍问卷、HCL-32轻躁狂检测表、综合自查清单、中国就诊指南等,形成概览-自评-治疗完整知识体系。
6. **新增ADHD注意缺陷多动障碍专题**: 系统化的ADHD知识体系,包含核心概览、自我评估与筛查指南、治疗与干预3份专业文档,特别涵盖成人ADHD自我诊断路径。
7. **新增工作效率与执行力专题**: 系统化的效率提升方法论,涵盖核心理论、执行力训练与高级策略3份专业文档。
8. **新增生育性别焦虑专题**: 从中国传统文化视角系统分析"重男轻女"导致的生育焦虑，包含11份专业文档。
9. **新增晨起血压健康专题 (Morning Blood Pressure)**: 晨起血压波动机制、临床管理、日常实践指南，共3份专业文档。
10. **新增《绝命毒师》专业影评体系**: 系统化的影视分析，涵盖专业影评、技术分析、行业分析、疗法应用指南、质量清单与补充材料，共6份专业文档。
11. **新增日常签到系统 (Daily Check-in)**: 签到核心方法与签到系统设计，共2份专业文档。
12. **新增日志写作疗法 (Journaling)**: 日志核心方法与治疗性日志写作，共2份专业文档。
13. **新增任务管理/GTD专题 (Task Management)**: 任务管理核心、高级策略与数字工具整合，共3份专业文档。

---

## 2026-02-26

1. **全库INDEX.md导航索引大规模补全**: 对全库5大支柱及所有子目录进行地毯式INDEX.md创建与更新，覆盖哲学、宗教、佛教、瑜伽、冥想、心理学、关系、性学、生物科学、人文艺术、媒体、个人成长等所有模块，共200余份INDEX.md导航文件。
2. **新增男性性健康专题 (Male Sexual Health)**: 系统化的男性性健康知识体系，涵盖男性解剖生理、勃起与唤起机制、射精与高潮类型、生育与生殖健康、前列腺高潮、性功能障碍常见问题、老化与雄激素变化、心理与关系因素、STI预防与安全，共10份专业文档。
3. **更新性学核心文档**: 升级性学概览、神经科学与生物学、临床应用等核心文档内容。
4. **新增媒体疗法专题 (Media Therapy)**: 新增媒体疗法概览、临床应用、安全伦理共6份专业文档。

---

## 2026-02-08

1. **架构 2.0 完整交付**: 实现了全库 5 大支柱的"地毯式"索引补全，确保无死角覆盖。
2. **超级个体 1.0**: 完成了超级个体商业与个人进化专题的 6 大核心模块建设。
3. **分布式导航**: 启用 `INDEX.md` 系统，根目录 README 实现轻量化与高可用性。

---

## 未提交变更 (Uncommitted, 截至 2026-04-09)

> 以下内容已在本地完成但尚未提交，待下次提交后正式归档。

1. **焦虑症体系全面扩展**: 升级焦虑障碍概览与治疗文档，新增焦虑评估工具综合、临床案例、跨文化视角、数字自助、预防早期干预、特殊人群、治疗监测随访等7份专业文档，新建恐慌障碍(panic-disorder)与社交焦虑(social-anxiety)子目录。
2. **新增职业倦怠专题 (Occupational Burnout)**: 新建occupational-burnout目录，构建职业倦怠知识体系。
3. **家庭系统排列案例扩展**: 新增家庭系统排列案例分析文档。
4. **手淫心理学专题**: 新建masturbation-psychology目录。
5. **性别动力学扩展**: 新建gender-dynamics子目录。
6. **性学手淫心理学扩展**: 新建masturbation-psychology目录。
