# Cinelume 影视研究所 — 影视全行业研究台实施计划

## 定位

作为 CEO Stack 的影视行业研究台，完整复刻 `jac-global/operation-center` 的工作台标准：
零依赖静态工作台（原生 HTML/CSS/JS，无构建无框架）、投行研报视觉语言、hash 路由 + 懒渲染、
每条数据带来源与置信度的引用账本（cite → 页底数据可靠性板块 → 回正文跳转闪金）、
确定性重算引擎 + 模拟器。**0 编造：每个数字可溯源，快照日期 2026-09-24。**

## 已确认范围（用户拍板）

1. **全球+中国双线**：全球格局为主线，中国市场独立专题。
2. **深度整合 cinelume-database**：395 部片单做片库视图，20 个专业门类做文档中心。
3. **引擎+模拟器**：影片分账瀑布引擎 + 市场评分引擎。

## 目录结构

```
cinelume-console/
├── console/
│   ├── index.html        # 壳：顶栏（标题/asOf/全局搜索）、侧栏六组导航、视图容器、页脚
│   ├── styles.css        # 设计令牌 + 研报视觉（纸底、衬线标题、等宽数字、金/墨强调、cite 角标三色）
│   ├── data.js           # DB 数据层：每段 _src 指向仓库/来源，只读
│   ├── cites.js          # DB.cites 引用账本：按视图 {t 主题, src 来源, rel 可靠性证明, acc 准确度证明, conf 置信度}
│   ├── engine.js         # 确定性重算：影片分账瀑布 + 市场评分，与模型文档同算法
│   ├── app.js            # 路由 + 懒渲染 + 引用系统 + 全局搜索 + 模拟器交互
│   ├── films.js          # 片库快照（生成器产物）
│   ├── docs.js           # 知识库文档快照（生成器产物）
│   └── china.js          # 中国市场专题模块（含中国专属图表）
└── scripts/
    └── build-library.mjs # 生成器：读 ../cinelume-database → films.js + docs.js，记录 _src
```

## 视图地图（16 视图，6 组）

| 组 | 视图 | 内容 |
|---|---|---|
| 产业总览 | overview 总览 | 全球+中国关键数、年度大事记、主线判断、六大组导航卡 |
| 市场研究 | global 全球票房 | Gower Street/Comscore 年度序列与区域结构、年度 Top 榜、宏观联动 |
| 市场研究 | china 中国市场 | 国家电影局/灯塔口径年度数据、银幕数、档期结构（春节/暑期/国庆）、国产进口与分账配额、出品方格局 |
| 市场研究 | windows 发行窗口 | 窗口期演变时间线、院线经济（AMC/Cineworld 财务）、分账比例、单银幕产出 |
| 公司研究 | studios 五大片厂 | Disney/WBD/Paramount(Skydance 并购后)/Universal/Sony：片单产出、市场份额、制片 P&L、IP 库存 |
| 公司研究 | streaming 流媒体 | Netflix/Disney+/Max/Prime Video：订阅、ARPU、内容开支、盈利转折点、广告层、churn |
| 公司研究 | talent 人才与经纪 | WGA/SAG-AFTRA/DGA 条款要点、片酬结构（前保/后端）、经纪格局（CAA/WME/UTA） |
| 产业纵深 | content 内容经济学 | 预算结构、绿光流程、P&A、各国税务激励地图、完片担保 |
| 产业纵深 | tech 技术前沿 | 虚拟制片（LED volume）、AI 生成（Sora/Veo 等）、摄影机与后期管线、AIGC 版权诉讼 |
| 产业纵深 | policy 政策与监管 | 各国激励政策对比、分级与审查（MPA/广电）、反垄断、窗口期监管 |
| 产业纵深 | redlines 风险与红线 | 供片过剩、流媒体减亏、罢工余波、中国配额与地缘、AI 分发风险 |
| 决策台 | sim 影片模拟器 | engine 驱动：预算/宣发倍数/口碑/排片/流媒体保底 → 瀑布图 + 净利 + 敏感性；预设档（A级大片/中等成本/恐怖类型/动画/中国档期片） |
| 决策台 | score 市场评分 | territory 评分引擎：需求/可入性/激励力度/配额风险/可沉淀，权重可调，同 operation-center 决策台交互 |
| 片库与知识 | films 片库 | 395 部片单：搜索、门类/年代/区域统计卡、列表排序 |
| 片库与知识 | docs 文档中心 | 20 个专业门类导航 + 文档内嵌阅读（深链 #/docs/路径），同 operation-center library 模式 |
| 片库与知识 | glossary 术语库 | 窗口期、四象限、P&A、gross/net、back-end、分账、档期等术语，全局术语弹框 |

每视图底部自动挂 `provBlock(view)` 数据可靠性板块；图表全部手写 SVG，零依赖。

## 引擎规格（engine.js）

- **影片分账瀑布**：assumptions（租金比例 ~50%、P&A 倍数、流媒体保底系数、税务返免、参与方池）× 输入（预算、宣发、口碑系数、排片、海外占比）→ 逐级瀑布（总收 → 院线租金 → 发行费 → P&A → 参与方 → 净利）+ 盈亏平衡点。与模拟器视图实时联动。
- **市场评分**：territory 多维（demand/quota_risk/incentive/entry/protectability）加权 → 0-100 分 + 分级阈值，权重可调即时重算。

## 数据研究计划（构建中并行联网核验）

| 主题 | 主来源（高置信） | 辅来源 |
|---|---|---|
| 全球票房 | Gower Street Analytics 年报、Comscore | MPA THEME 报告 |
| 中国市场 | 国家电影局年度数据、广电总局备案公示 | 灯塔/猫眼专业版、艺恩 |
| 片厂与流媒体 | 各公司 10-K/季报/投资人信 | Nielsen The Gauge、Antenna |
| 人才与工会 | WGA/SAG-AFTRA/DGA 官方协议摘要 | Variety/THR/Deadline 报道 |
| 政策激励 | 各国 film commission 官方费率表 | PwC E&M Outlook |
| AI 与技术 | 官方发布与法院文书 | Screen Daily、行业研究 |

每条引用记 {主题, 来源, 可靠性证明, 准确度证明, conf 高/中/低}；查证不到的数字宁可标"低/待校准"也不编造。

## 执行阶段

1. **骨架**：index.html + styles.css + app.js 路由壳 — 打开即可导航。
2. **数据研究**：按主题并行联网核验 → data.js + cites.js（含置信度）。
3. **视图渲染**：16 个 RENDER.* + SVG 图表 + 引用账本挂接。
4. **引擎与模拟器**：engine.js + sim/score 视图交互（滑杆、预设、敏感性）。
5. **片库与文档整合**：build-library.mjs 生成 films.js/docs.js（_src 指回 cinelume-database 源文件），films/docs 视图。
6. **验收**：Chrome 逐视图走查（渲染、角标跳转、模拟器重算、片库搜索、无控制台报错），引用账本抽验，README 收尾。

## 验收标准

- 16 视图全部渲染，hash 深链可用，移动端不崩。
- 每个上标角标可跳转页底来源并回正文闪金；无角标的数字不允许出现。
- 模拟器改参数即时重算且与文档算法一致；权重调整即时重评分。
- 片库 395 部可搜可筛；文档中心可按门类导航、内嵌阅读。
- 零外部依赖：file:// 直接打开即用。
