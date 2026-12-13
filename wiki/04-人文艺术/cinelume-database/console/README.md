# Cinelume 影视研究所 — 影视全行业研究台

CEO Stack 的影视行业研究台。零依赖静态单页应用（原生 HTML/CSS/JS，无构建、无框架、无外部请求），
`file://` 直接打开即用。视觉语言与架构对齐 `jac-global/operation-center`（投行研报标准）。

## 打开方式

直接双击 `console/index.html`，或在仓库根目录起静态服务：

```bash
python3 -m http.server 8899
# http://127.0.0.1:8899/console/index.html
```

## 结构（16 视图 · 6 组）

| 组 | 视图 |
|---|---|
| 产业总览 | overview 总览 |
| 市场研究 | global 全球票房 · china 中国市场 · windows 发行窗口 |
| 公司研究 | studios 五大片厂 · streaming 流媒体 · talent 人才与经纪 |
| 产业纵深 | content 内容经济学 · tech 技术前沿 · policy 政策与监管 · redlines 风险与红线 |
| 决策台 | sim 影片模拟器 · score 市场评分 |
| 片库与知识 | films 片库（392 部） · docs 文档中心（20 门类 / 1,001 篇） · glossary 术语库 |

## 文件

- `index.html` 壳：侧栏六组导航、顶栏（面包屑 / 机密章 / 全局搜索 / 时钟）、视图容器、术语弹框
- `styles.css` 设计令牌与组件：冷纸面、藏蓝报告线、金印章、booktabs 三线表、深色数据舱、引用角标
- `data.js` 数据层（唯一真相层）：每段 `_src` 可溯源；`DB.model` 为引擎参数
- `cites.js` 引用账本：按视图逐条 {主题, 来源, 可靠性证明, 准确度证明, 置信度}，快照 2026-09-24
- `engine.js` 确定性重算：影片分账瀑布（sim）+ 市场评分（score），同输入必同输出
- `app.js` 路由 / 懒渲染 / 引用互跳 / 全局搜索 / 模拟器与评分的实时重算
- `china.js` `views.js` `libviews.js` 视图模块（向 `RENDER`/`BIND` 注册）
- `films.js` `docs.js` 生成快照（勿手改，重跑生成器更新）

## 数据与引用标准

- 每个数字带上标角标，点击跳页底「数据可靠性」板块：来源、可靠性证明、准确度证明、回正文。
- 置信度三级：高 = 官方原文与可复算；中 = 已交叉核验的估算；低 = 待校准假设。查证不到宁可标注，不编造。
- 主来源：Gower Street / Comscore / 国家电影局 / 各公司年报与 IR / BFI·CNC·Ausfilm 等官方费率页 / Nielsen / Antenna / 法院案卷与工会官网。

## 片库与文档中心再生成

在仓库根目录执行：

```bash
node scripts/build-library.mjs   # 读仓库根目录的内容门类 → console/films.js + console/docs.js
```

生成器是确定性的：内容不变时重跑得到逐字节相同的结果，CI 会校验快照是否与内容同步。
核心工艺门类（00-09、12、15-20）全量内嵌正文；影评 / 视频论文 / 专题三个巨型库仅索引并回链源文件。
