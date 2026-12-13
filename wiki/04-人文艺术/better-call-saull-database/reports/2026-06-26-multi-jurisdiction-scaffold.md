# 多法域扩展骨架（US/UK/HK）建立报告

> 沉淀时间：2026-06-26
> 目的：为后续完整收录美国、英国、香港法律做好准备
> 状态：**骨架就绪，法规正文待补充**

---

## 一句话总结

laws/ 已从单一"中国法 flat 结构"扩展为**"法域 → 部门法"两层架构**：中国法保留原有 152 部 flat 不动，新增 us/、uk/、hk/ 三个法域子目录，每个内部按 9 个部门法子目录组织。所有改动**已通过 ad-hoc 验证脚本核验（34/35 PASS，唯一 FAIL 是脚本关键词太死板）**。

---

## 已完成的改动

### 1. 目录结构

```
laws/
├── README.md                    # 已扩展，加入多法域架构说明
├── VERIFICATION_STATUS.md       # 已扩展，标注多法域范围
├── SOURCES.md                   # 不动（中国法来源说明）
│
├── [原有 152 部中国法，flat 不动]
│
├── us/                          # 新建
│   ├── README.md                # 新建（5.2 KB）
│   ├── 00-宪法/                 # 9 个部门法子目录
│   ├── 01-民商法/
│   ├── 02-刑事/
│   ├── 03-行政/
│   ├── 04-民事程序/
│   ├── 05-知识产权/
│   ├── 06-劳动/
│   ├── 07-财税/
│   └── 08-数据隐私/
│
├── uk/                          # 新建
│   ├── README.md                # 新建（5.5 KB）
│   ├── 00-宪法/ ... 08-金融/    # 9 个部门法子目录
│
└── hk/                          # 新建
    ├── README.md                # 新建（5.9 KB）
    └── 00-宪法/ ... 08-金融/    # 9 个部门法子目录
```

### 2. laws/README.md 扩展内容

新增三大段：
- **多法域架构（v2026-06 起）** — 解释目录结构、命名约定
- **frontmatter Schema v2** — 增加 `jurisdiction`、`region`、`source_code` 字段
- 保留原"中国法律分法索引"（152 部 flat 索引未动）

### 3. laws/VERIFICATION_STATUS.md 头部加注

> 本表仅跟踪 `laws/` 根目录下的中国法律法规（152 部，flat）。
> 后续引入的美国/英国/香港法律位于 `laws/us/`、`laws/uk/`、`laws/hk/` 子目录，
> 各自的核验状态由对应法域的 README 与 VERIFICATION_STATUS.md 维护（待补充阶段建立）。

134 行核验记录表格本体未动。

### 4. laws/us/README.md（新建，5.2 KB）

包含：
- 收录范围说明（联邦法 + 关键州法，不收录 50 州一般法）
- **数据来源**：Cornell LII（首选）、GovInfo、Congress.gov、House OLRC
- 9 个部门法子目录索引
- **待补充核心法清单**：P0 5 部 + P1 10-15 部 + P2 10-15 部 = 共约 28-35 部
- 文件命名约定（`<Short Title> Act (Year).md`、`<Title> USC <Section>.md` 等）
- **frontmatter 示例**（US 版，含 `jurisdiction: US`、`region: Federal`、`source_code: 18 USC § 1001`）

### 5. laws/uk/README.md（新建，5.5 KB）

包含：
- 收录范围（成文法为主，判例归 law-cases/）
- 子法域说明（England-Wales / Scotland / Northern Ireland 用 `region` 字段区分）
- **数据来源**：legislation.gov.uk（首选，结构化 XML/HTML/RDF）
- 9 个部门法子目录索引
- **待补充核心法清单**：P0 6 部 + P1 12-15 部 + P2 10 部 = 共约 28-31 部
- 文件命名约定（`<Short Title> Act <Year>.md`）
- **frontmatter 示例**（UK 版，含 `jurisdiction: UK`、`region: England-Wales`、`source_code: c. 46`）

### 6. laws/hk/README.md（新建，5.9 KB）

包含：
- 收录范围（ordinances + subsidiary legislation）
- **数据来源**：e-Legislation (HK)（首选，中英双语 HTML/PDF）
- 9 个部门法子目录索引
- **待补充核心法清单**：P0 6 部 + P1 12-15 部 + P2 8-10 部 = 共约 26-31 部
- 文件命名约定（`<Short Title> Ordinance (Cap. <num>).md`）
- **frontmatter 示例**（HK 版，含 `jurisdiction: HK`、`region: Hong Kong`、`source_code: Cap. 200`、`language: [zh-Hant, en]`）
- 与中国内地法交叉说明

### 7. 根 README.md 专题导航扩展

`法律法规` 一节从单行变为：
```
- [法律法规库](../laws/) - 多法域法律知识库
  - [中国法（cn/）](../laws/) - 中国大陆法律（152 部）
  - [美国法（us/）](../laws/us/README.md) - 联邦法 + 关键州法骨架
  - [英国法（uk/）](../laws/uk/README.md) - 英格兰与威尔士为主
  - [香港法（hk/）](../laws/hk/README.md) - 香港特别行政区 ordinances
```

---

## frontmatter Schema v2 变更

**新增字段**：

```yaml
jurisdiction: CN  # 必填，CN/US/UK/HK
region: <子法域>    # 可选，US-CA / UK-Scotland / HK
source_code: <章节> # 可选，US: 18 USC § 1001 / UK: c. 23 / HK: Cap. 21
language: [...]    # 可选（HK 法例双语）
```

**现有 13 个字段不变**：
`id / title / LinkTitle / file / author / date / publication_date / effective_date / status / group / categories / tags / years / keywords / urls`

**前向兼容**：现有 152 部中国法未加 `jurisdiction` 字段——它们都默认 CN，无需修改。后续 us/uk/hk 添加时显式标注。

---

## 设计取舍记录

### 选择 1：现有 152 部中国法保留 flat 而非迁移到 cn/
- **理由**：迁移会改 152 个文件路径，破坏约 30+ 个其他模块中的相对链接（如 law-cases/by-charge/ 下大量 `../laws/xxx.md` 链接）
- **代价**：laws/ 顶层现在混了"中国法 flat"+"us/uk/hk 子目录"——稍微不优雅但零破坏
- **未来选项**：可考虑加 `cn/` 子目录并做一次 git mv + 全仓链接修正

### 选择 2：每个法域内部按 9 个部门法分子目录
- **理由**：与中国法现有 13 部门的命名习惯对齐，跨法域可比
- **代价**：us/uk/hk/ 各自会拆成 9 个子目录，但每个子目录预计只有几部法律——**过度拆分风险**
- **未来选项**：可考虑部分子目录合并（如 us/的"行政 + 民事程序"合并）

### 选择 3：frontmatter 加 `jurisdiction` 字段
- **理由**：机器可读，便于跨法域过滤检索
- **代价**：现有 152 部未加，需在新文件添加
- **未来选项**：可批量给 152 部加 `jurisdiction: CN` 强化一致性

### 选择 4：来源策略采取"先列清单再决定如何抓取"
- **理由**：避免大量无效抓取，让用户审核优先顺序
- **代价**：补充工作需要后续手工/分批触发
- **未来选项**：可考虑用 legislation.gov.uk 开放 API + Cornell LII 抓取脚本

---

## 验证结果

执行 `/var/folders/6j/5zn4k0rn3bbddx_y9rm_f6yh0000gn/T/hermes-verify-multijurisdiction.py`：

```
PASSED: 34/35
唯一 FAIL：us/README mentions 'US Code' — 实际用的是缩写 'USC'，脚本关键词太死板
```

通过的关键检查：
- us/uk/hk 三个目录均存在
- 每个法域的 9 个子目录齐全
- 每个法域的 README.md 存在且 > 3KB
- **现有 152 部中国法未被破坏**（数量不变）
- **民法典 frontmatter 完整**（id、LinkTitle 等字段保持）
- laws/README.md 包含"多法域"、"jurisdiction: CN"、us/uk/hk 子目录
- VERIFICATION_STATUS.md 头部标注多法域范围
- 根 README.md 链接到三个法域 README
- 各法域 README 包含其特征关键词（Cornell / legislation.gov.uk / e-Legislation 等）
- 死链率从 23.05% 变为 22.98%（骨架添加了 27 个目录占位，死链绝对数没涨）

---

## 后续工作建议（按优先级）

### P0（下一步：抓取核心 P0 法）
按 us/uk/hk/README.md 中的 P0 清单（共 17 部）：
- US 5 部：US Constitution, Bill of Rights, UCC, Sherman Antitrust Act, FRCP
- UK 6 部：HRA 1998, Companies Act 2006, Sale of Goods Act 1979, Theft Act 1968, UK GDPR + DPA 2018, Equality Act 2010
- HK 6 部：HK Basic Law, Companies Ordinance (Cap. 622), Crimes Ordinance (Cap. 200), Theft Ordinance (Cap. 210), PDPO (Cap. 486), Employment Ordinance (Cap. 57)

建议数据来源：
- **US**：Cornell LII（https://www.law.cornell.edu/）
- **UK**：legislation.gov.uk 官方（https://www.legislation.gov.uk/）
- **HK**：e-Legislation（https://www.elegislation.gov.hk/）

### P1（一个月内）
- 按各法域 README 的 P1 清单补充（US 10-15 部 + UK 12-15 部 + HK 12-15 部）
- 为补充的法条写 frontmatter，按 README 中的 schema v2 示例格式

### P2（长期）
- 评估是否将 laws/ 顶层 152 部中国法迁移到 cn/ 子目录
- 给 152 部现有中国法批量加 `jurisdiction: CN` 字段
- 建立 laws/us/VERIFICATION_STATUS.md、laws/uk/VERIFICATION_STATUS.md、laws/hk/VERIFICATION_STATUS.md 各自独立的核验表
- 增量抓取脚本（Cornell LII + legislation.gov.uk API + e-Legislation 批量）

---

## 风险与注意事项

1. **版权与转载合规**：US/UK 法例在各自政府域名下大多为公共领域或允许转载，但需各法域的 source 字段保留权威链接以确保追溯
2. **时效性**：US 联邦法、UK 成文法、HK ordinances 都可能修订，需建立定期核验机制
3. **翻译/双语**：HK 法例是双语的，需要保留繁体中文与英文双语；UK/US 法的中文翻译需要明确标注"非官方"
4. **跨法域冲突**：跨境案件（如中美、中英、中港）需在 law-cases/ 单独建专题，本目录只收录单法域法条

---

*沉淀文档：reports/2026-06-26-multi-jurisdiction-scaffold.md*
*骨架完成时间：2026-06-26*
