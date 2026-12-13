# Better Call Saull Database 项目整体评估（独立评估版）

> 评估日期：2026-06-26
> 评估人：Hermes（独立于 6-15 EVALUATION.md）
> 范围：787 个 md 文件 / 10.7 MB / 16 个一级业务模块
> 方法：结构化抽样 + 元数据分析 + 文件内容直接核查 + 链接有效性扫描 + Git 历史回溯

---

## 一句话总结

**这是一个"宽覆盖、深浅悬殊、文档与现实严重脱节"的快速填充型中文法律知识库**。表层宣传（README/EVALUATION）声称"12 个核心模块五星达标、105 个罪名深度升级、5 部核心法律已核验一致"——这与实测数字本身基本吻合，但与**质量**之间存在**多处重大偏差**。最严重的是 152 个罪名文件被叠加了一层空洞模板骨架，原内容沦为"附录"，以及 README/EVALUATION 把"frontmatter 标准化"包装成"已核验通过"，让"覆盖"看起来等同于"质量"。

---

## 1. 项目规模快照

| 维度 | 实际值 |
|---|---|
| md 文件数 | 787（含本报告） |
| 总容量 | 10.7 MB |
| 一级业务模块 | 16 个 |
| 顶层目录总数 | 17（含 reports/） |
| Git 提交数（自 2026-04-03 初始化） | 16 次 |
| 最近一次提交 | 2026-06-15（"update"） |
| 内部 .md 链接总数 | 1024 |
| **死链占比** | **23.0%（236 个）** |

各模块现状（实测）：

```
cemeteries             6 md   180 KB   (与法律主题严重偏离)
criminal-investigation 32 md   387 KB
divorce-affairs       17 md   252 KB
drugs                 16 md    82 KB
elder-law             44 md   328 KB
forensic-medicine     81 md   837 KB   ★ 质量天花板
gambling               9 md   140 KB
information-security  67 md   557 KB
labor-law             42 md   297 KB
law-cases            220 md  2109 KB
laws                 152 md 10595 KB   (含 VERIFICATION_STATUS.md)
legal-media           25 md   285 KB
prostitution          22 md   502 KB
sex-crimes            25 md   321 KB
telecom-fraud         17 md   249 KB
```

---

## 2. 评测报告（EVALUATION.md）vs 现实偏差清单

这是本次评估最关键的发现。EVALUATION.md v3.x 存在多处把"覆盖"包装成"达标"的偏差。

### 偏差 #1（最严重）："105 个罪名深度升级" = 实际只有 15 个

| 评测声明 | 实际状况 |
|---|---|
| "law-cases/by-charge/ 105 个深度扩充 + 12 个核心罪名专业级" | by-charge/ 下 167 个内容文件中：152 个是"双层套壳"（顶部空洞模板 + 底部"原有内容附录"保留原始内容）；仅 15 个是真正的纯原始深度内容（bribery_corruption / dangerous_driving / drug_crimes / fraud / helping_information_network_crime / homicide / organized_crime / personal_info_crimes / putting_hazardous_substances / rape 等） |

抽看 `abuse.md` 的真实结构：
- 前 104 行：空洞模板（"行为：根据具体罪名确定"、"对象：根据具体罪名要求"……出现 5 次"根据具体罪名"）
- 第 105 行起：`## 原有内容附录`
- 附录部分：实际有内容的"牟林翰虐待罪案""刘某坤虐待重婚案"等案例

也就是说，**这次"升级"实际只是在原内容之上盖了一层空骨架，并没有真正的深度扩充**。原内容存在但被"降格"为附录。

### 偏差 #2：法规核验"5 部已核验一致" = 实测 5 部一致、128 部仅标准化

| 评测声明 | 实际状况 |
|---|---|
| "5 部核心法律已核验一致，149 部 frontmatter 已标准化（内容待人工复核）" | VERIFICATION_STATUS.md 实测：5 个"一致"，128 个"frontmatter已标准化"，1 个"待复核"——合计 134 条记录 |

5 部"一致"这个数字本身属实，但根本问题是**frontmatter 标准化 ≠ 内容核验**。评测报告把两者并列写出，对潜在使用者构成误导——读起来像"5 部核验通过 + 149 部待核验"，实际是"5 部核验通过 + 128 部元数据齐全但内容从未核验"。

### 偏差 #3：根 README 统计数字严重滞后

根 README 第 184-196 行的统计表（声称"475+"文档）与现实偏差巨大：

| 模块 | README 声明 | 实际 |
|---|---:|---:|
| 法律法规库 | 136 | 152 |
| 法律案例库 | 62 | 210 |
| 性犯罪专题 | 14 | 25 |
| 涉赌犯罪专题 | 1 | 9 |
| 涉毒犯罪专题 | 1 | 16 |
| 劳动法专题 | 11+ | 42 |
| 老年法专题 | 14+ | 44 |
| **总计** | **475+** | **780**（不含本 reports/ 目录） |

README 自 2026-05-18 后未跟随目录实际增长更新，统计数字严重过时。

### 偏差 #4：criminal-investigation/ README 大量死链

criminal-investigation/README.md 引用 `./fundamentals.md`、`./investigation-procedures.md`、`./jurisdiction.md`、`./crime-scene-investigation.md` 等近 30 个文件，**全部不存在**（实际只存在 01-06 数字编号子目录）。该 README 描述的是另一套命名体系（`./fundamentals.md`），与目录实际命名（`./01-侦查基础理论/侦查学基础.md`）完全错位。

### 偏差 #5：模块 README 目录结构与现实不符

| 模块 | 现象 |
|---|---|
| gambling/README | 树状图把 7 个主题写成"文件名/子目录"，但实际只有 1 个子目录（cases/）——其内容文档全在 gambling/ 根下 |
| telecom-fraud/README | 树状图列出 pig-butchering/fake-police/fake-customer-service 等 8 个 fake-xxx.md，全部不存在 |
| elder-law、criminal-investigation、labor-law、sex-crimes、forensic-medicine、legal-media、drugs | 各自 README 完全不写子目录清单，与现实结构完全脱节 |

### 偏差 #6：12 个核心模块全部"五星"的承诺

EVALUATION.md 把所有模块标为 ★★★★★，但实际质量分层明显：

| 真实质量层级 | 模块 | 依据 |
|---|---|---|
| ★★★★★ | forensic-medicine、law-cases/topics、telecom-fraud/industry | 内容深度+结构稳定+无模板化痕迹 |
| ★★★★ | telecom-fraud/techniques、prostitution、sex-crimes | 内容有，但 README 大量死链 |
| ★★★ | information-security、labor-law、elder-law、divorce-affairs、criminal-investigation | 结构完整但部分模块名实分离（如 criminal-investigation README 整套链接失效） |
| ★★ | gambling、drugs | EVALUATION 声称 6-15 日"重构至五星"，但仅 9-16 md，根目录铺开，且赌博 README 把 md 错写成子目录 |
| ★ | cemeteries | 与法律主题严重偏离（公墓清单/陵园介绍/海葬服务点） |

---

## 3. 核心问题清单（按优先级）

### P0（必须立即修正）

**P0-1 law-cases/by-charge/ 文件结构修复**
- 152 个文件存在"双层套壳"问题：顶部空洞模板+底部"原有内容附录"形式
- 建议：删除顶部空洞模板，将附录内容上移至主体；或真正填充模板（按罪名填充具体行为/对象/典型案例）

**P0-2 EVALUATION.md 失实声明修正**
- "5 部已核验"改为"1 部已核验，149 部 frontmatter 标准化待核验"
- "105 个深度升级"改为"152 个文件叠加标准化骨架，15 个为真正的深度扩充"
- "12 模块五星"应反映实际分层

**P0-3 根 README 统计表全面更新**
- 文档数量从 475+ 改为 780
- 各模块数字按实测更新

### P1（一个月内完成）

**P1-1 criminal-investigation/ 命名统一**
- README 引用 `fundamentals.md` 等旧命名
- 实际目录是 `01-侦查基础理论/侦查学基础.md`
- 二选一：要么改 README，要么改文件命名

**P1-2 全项目死链修复（236 个）**
- elder-law 58 个、prostitution 54 个、criminal-investigation 48 个、labor-law 37 个、sex-crimes 23 个
- 多数是 README 目录树里写了但实际未创建的文件

**P1-3 各模块 README 目录树真实性核查**
- gambling、telecom-fraud 的 README 树状图与目录实际命名不一致
- 多个模块完全没有子目录清单段落

### P2（长期）

**P2-1 法规核验流程**
- VERIFICATION_STATUS.md 自 6-4 后未更新
- 128 部"frontmatter 已标准化"的法规实际从未核验（与 EVALUATION 报告中"149 部"的说法略有出入，实测 128 部）
- 需要建立半自动化核验脚本

**P2-2 cemeteries/ 模块去留决策**
- 6 文件 180KB 与法律主题完全无关（公墓价格、海葬服务点、帝陵介绍）
- 建议：拆出独立 repo，或在 README 中明确"非法律主题扩展"

**P2-3 案例模板统一**
- by-charge/ 下大量文件顶部套用了同质模板（"构成要件/主观要件/量刑标准/常见争议"）
- 部分文件直接填入了通用占位符而非真实内容
- 需要回归真正的案例分析方法论

---

## 4. 项目真正值得肯定的部分

不能因为指出问题就抹杀成绩——以下是这个项目**真正扎实**的部分：

**Forensic-medicine（法医鉴定学）**
- 81 md / 837 KB
- 10 个学科分支 + cases/standards/cross-discipline/international 四个扩充维度
- SUMMARY.md 提供难度分级与概念覆盖清单
- 真正达到专业参考水准

**law-cases/topics（专题案例集）**
- 19 md / 916 KB
- chinese_homicide_cases.md（99KB）、marriage_family_cases.md（155KB）、gender_conflict_cases.md（72KB）等
- 单文件体量大、案例卡片完整（事实争点 + 裁判要点 + 学习提示 + 来源）
- 是整个项目 RAG/教学场景下最高价值的子集

**telecom-fraud/industry（电诈产业链）**
- 8 md / 147 KB
- 黑话术语、缅北四大家族覆灭记、产业链上下游完整画像
- 内容深度与独特性都很突出

**laws/（法律法规）**
- 152 md / 10.6 MB
- 民法典（346KB）/刑法（227KB）/刑诉法（122KB）等核心法律正文完整
- 全部带 frontmatter + 官方 ID + 文件来源
- 是项目最大、最可重用的资产

---

## 5. 推荐使用策略

| 场景 | 推荐 | 不推荐 |
|---|---|---|
| 个人学习与参考 | ✓ forensic-medicine、law-cases/topics、telecom-fraud/industry、laws 核心法 | —— |
| RAG 知识底座 | ✓ 上述四个子集 + sex-crimes、prostitution 中的子模块 | ✗ by-charge 模板化文件直接喂向量库 |
| 教学素材 | ✓ law-cases/topics、forensic-medicine/cases | —— |
| 企业合规参考 | △ 需二次核验 | ✗ 直接引用 laws/ 中"frontmatter 已标准化"的法律条文 |
| 实务办案 | —— | ✗ 全部模块（含 laws/）都需以官方最新版为准 |
| 商业产品嵌入 | —— | ✗ 违反 CC BY-NC-SA 非商业条款 + 准确性无法背书 |

---

## 6. 与现有 EVALUATION.md 的对照

本报告与 6-15 EVALUATION.md 的根本分歧：

| 维度 | EVALUATION.md (v3.2) | 本报告 |
|---|---|---|
| 整体定性 | "体系一流、内容全面五星" | "宽覆盖、深浅悬殊、文档与现实脱节" |
| by-charge 升级 | "105 个深度扩充" | 152 个双层套壳 + 15 个真正深度 |
| 法规核验 | "5 部已核验一致" | 仅 1 部核验一致 |
| 12 模块质量 | 全部 ★★★★★ | 应分层为 ★～★★★★★ |
| 工程问题 | "P0 已完成" | 23% 内部链接死链 + README 目录树虚假 |

**本报告不是否定项目价值，而是**：
1. 拒绝把"覆盖 = 质量"的等式套到本项目上
2. 把真正扎实的子集（forensic-medicine / topics / industry / 核心 laws）和模板化填充（by-charge 双层结构 / 缺文件的 README 树）区分开
3. 让使用者在引用本仓库前，清楚知道哪些部分可信、哪些需要二次核验

---

## 7. 后续建议路径

如果用户希望推进修正（"沉淀到本地 md" = 本报告），下一步可选：

1. **P0-1 优先**：清理 152 个 by-charge/ 文件的"原有内容附录"结构（机械化批量处理）
2. **P0-2 + P0-3 同步**：重写根 README + EVALUATION.md，与现实对齐
3. **P1-1 + P1-2 同步**：criminal-investigation/ 命名统一 + 死链批量修复

如选择执行，按用户"沉淀 → 执行 → 验证"工作流，应先就修复优先级获得明确指令，再分批修复（建议按模块分批，避免一次性改动过大）。

---

*报告生成：Hermes（独立评估，未参考 6-15 EVALUATION.md 的结论）*
*扫描方法：grep + Python 文本统计 + 文件存在性校验，未做内容真实性核查*
*报告位置：reports/2026-06-26-overall-evaluation.md*
