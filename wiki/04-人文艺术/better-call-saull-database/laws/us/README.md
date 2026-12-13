# 美国法律（United States Law）

> 美国联邦法 + 关键州法
> 状态：**骨架已就绪，法规正文待补充**

---

## 范围

本目录收录对美国法律实务有参考价值的联邦法和代表性州法。

**重点收录**：
- **联邦层**：US Constitution + 联邦成文法（United States Code, USC 主要章节）+ 联邦程序规则
- **州层**：仅收录**跨州适用**或**示范法**性质的代表性州法（如 UCC、CCPA 的原始加州版本）

**不收录**：
- 各州一般法（50 个州各 100+ 部法律，会爆炸）
- 案例法（判例归入 law-cases/）
- 联邦法规细则（CFR）——优先收录成文法，CFR 链接到电子 CFR

---

## 数据来源（权威链接）

| 来源 | 网址 | 覆盖 | 适合场景 |
|---|---|---|---|
| **Cornell Legal Information Institute (LII)** | https://www.law.cornell.edu/ | USC + CFR + 宪法 + 案例 | **首选**：结构化、长期稳定 |
| **GovInfo** | https://www.govinfo.gov/ | 官方成文法 + 公报 | 权威但格式松散 |
| **Congress.gov** | https://www.congress.gov/ | 国会立法历史 | 需要追溯立法过程时 |
| **U.S. Code (House OLRC)** | https://uscode.house.gov/ | USC 官方版 | 最权威 |
| **Justia** | https://law.justia.com/ | 综合 | 次选 |
| **FindLaw** | https://findlaw.com/ | 综合 | 次选 |

---

## 部门法索引

| 部门 | 子目录 | 收录重点 |
|---|---|---|
| 宪法 | [00-宪法](./00-宪法/) | US Constitution + Bill of Rights + 各修正案 |
| 民商法 | [01-民商法](./01-民商法/) | UCC（统一商法典）、Securities Act 1933/1934、Exchange Act、Antitrust（Sherman/Clayton/FTC Acts） |
| 刑事 | [02-刑事](./02-刑事/) | USC Title 18（犯罪与刑事程序）、Federal Criminal Code |
| 行政 | [03-行政](./03-行政/) | Administrative Procedure Act (APA)、Regulatory Flexibility Act |
| 民事程序 | [04-民事程序](./04-民事程序/) | Federal Rules of Civil Procedure (FRCP)、Federal Rules of Evidence (FRE) |
| 知识产权 | [05-知识产权](./05-知识产权/) | Patent Act (35 USC)、Copyright Act (17 USC)、Lanham Act (Trademark) |
| 劳动 | [06-劳动](./06-劳动/) | FLSA、NLRA、Title VII、ADA、ADEA、FMLA、OSHA |
| 财税 | [07-财税](./07-财税/) | Internal Revenue Code (26 USC) |
| 数据隐私 | [08-数据隐私](./08-数据隐私/) | CCPA（加州）、CPRA、CPRA 修正、Virginia CDPA、Colorado CPA |

---

## 待补充核心法律清单（建议首批 30-50 部）

### 必收 P0（5 部）
1. **U.S. Constitution** — 1787 制定，27 修正案
2. **Bill of Rights** — 前 10 修正案独立版本
3. **Uniform Commercial Code (UCC)** — 跨州商事基础
4. **Sherman Antitrust Act** (1890, 15 USC §§ 1-7)
5. **Federal Rules of Civil Procedure (FRCP)** — 联邦民事程序核心

### 高优先级 P1（10-15 部）
6. Securities Act of 1933 (15 USC §§ 77a-77aa)
7. Securities Exchange Act of 1934 (15 USC §§ 78a-78kk)
8. Clayton Act (15 USC §§ 12-27)
9. Federal Trade Commission Act (15 USC §§ 41-58)
10. Administrative Procedure Act (5 USC §§ 551-559)
11. Title 18 USC（犯罪与刑事程序主要章节：§§ 1001, 1341, 1343, 1951 等）
12. Federal Rules of Evidence (FRE)
13. Patent Act (35 USC)
14. Copyright Act (17 USC)
15. Lanham Act (15 USC §§ 1051-1127)
16. Fair Labor Standards Act (FLSA, 29 USC §§ 201-219)

### 中优先级 P2（10-15 部）
17. National Labor Relations Act (NLRA)
18. Title VII of Civil Rights Act 1964
19. Americans with Disabilities Act (ADA)
20. Age Discrimination in Employment Act (ADEA)
21. Family and Medical Leave Act (FMLA)
22. Occupational Safety and Health Act (OSHA)
23. Internal Revenue Code (Title 26 USC) — 选核心 subchapter
24. Bank Secrecy Act
25. Foreign Corrupt Practices Act (FCPA)
26. California Consumer Privacy Act (CCPA)
27. California Privacy Rights Act (CPRA)
28. HIPAA (Health Insurance Portability and Accountability Act)

---

## 文件命名约定

- **联邦成文法**：`<Short Title> Act (Year).md`，如 `Sherman Antitrust Act 1890.md`
- **USC 章节**：`<Title> USC <Section>.md`，如 `18 USC § 1001.md`
- **规则**：`<Rule Set> (Year).md`，如 `Federal Rules of Civil Procedure 2024.md`
- **宪法**：单独 `US Constitution.md` + `Bill of Rights.md`
- **州法**：`<State> <Short Title>.md`，如 `California CCPA.md`

---

## frontmatter 示例（US）

```yaml
---
id: 18-usc-1001
title: 18 USC § 1001 - Fraud and False Statements
LinkTitle: 18 USC § 1001 (Federal)
file: 18_USC_1001.html
author: United States Congress
date: '1948-06-25'
publication_date: '1948-06-25'
effective_date: '1948-09-01'
status: 有效
group: 联邦成文法
categories:
  - 刑事
  - 联邦法
  - 欺诈类犯罪
tags:
  - Congress
  - Federal
  - White Collar Crime
  - False Statements
years:
  - 1948
  - 2024
keywords:
  - false statement
  - federal crime
  - materiality
urls:
  - https://www.law.cornell.edu/uscode/text/18/1001
  - https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title18-section1001
jurisdiction: US
region: Federal
source_code: 18 USC § 1001
---
```

---

*本骨架于 2026-06-26 建立。法规正文待补充。*
