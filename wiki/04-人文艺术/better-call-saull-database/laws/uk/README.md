# 英国法律（United Kingdom Law）

> 英格兰与威尔士法为主，苏格兰/北爱尔兰差异处单独标注
> 状态：**骨架已就绪，法规正文待补充**

---

## 范围

英国法采用"成文法（statute）+ 判例法（case law）"双轨制。本目录**仅收录成文法**，判例法归入 law-cases/。

**重点收录**：
- **现行有效的成文法 Public General Acts**（自 1988 年起电子化）
- **历史性宪法性成文法**（如 Magna Carta 1215、Habeas Corpus Act 1679、Bill of Rights 1689）
- **欧盟法保留条款**（EU Retained Law / UK GDPR 等 Brexit 后转化法律）

**子法域说明**：
- **England & Wales**：绝大多数现代成文法适用
- **Scotland**：民事与刑事体系独立，部分法律单列（如 Scotland Act 1998）
- **Northern Ireland**：与 E&W 高度相似但有差异（如 Employment Rights 北爱版）
- 差异文件用 `UK-Scotland` / `UK-NI` 标注 `region` 字段

---

## 数据来源（权威链接）

| 来源 | 网址 | 覆盖 | 适合场景 |
|---|---|---|---|
| **legislation.gov.uk** | https://www.legislation.gov.uk/ | **官方权威**——所有 UK 成文法 | **首选** |
| **英国最高法院** | https://www.supremecourt.uk/ | 案例 | 判例查询 |
| **Justice.gov.uk** | https://www.gov.uk/government/organisations/ministry-of-justice | 司法部官方 | 司法政策 |
| **British and Irish Legal Information Institute (BAILII)** | http://www.bailii.org/ | 案例 + 部分立法 | 次选 |

legislation.gov.uk 提供结构化 XML/HTML/RDF，**最适合批量抓取**。

---

## 部门法索引

| 部门 | 子目录 | 收录重点 |
|---|---|---|
| 宪法 | [00-宪法](./00-宪法/) | Constitutional Reform Act 2005、Scotland Act 1998、Bill of Rights 1689、HRA 1998 |
| 民商法 | [01-民商法](./01-民商法/) | Companies Act 2006、Sale of Goods Act 1979、Contracts (Rights of Third Parties) Act 1999、Consumer Rights Act 2015 |
| 刑事 | [02-刑事](./02-刑事/) | Theft Act 1968、Fraud Act 2006、Sexual Offences Act 2003、Offences Against the Person Act 1861 |
| 司法 | [03-司法](./03-司法/) | Senior Courts Act 1981、County Courts Act 1984、Access to Justice Act 1999 |
| 行政 | [04-行政](./04-行政/) | HRA 1998、Freedom of Information Act 2000、Administrative Justice & Tribunals Act 2007 |
| 知识产权 | [05-知识产权](./05-知识产权/) | Copyright, Designs and Patents Act 1988、Patents Act 1977、Trade Marks Act 1994 |
| 劳动 | [06-劳动](./06-劳动/) | Employment Rights Act 1996、Equality Act 2010、National Minimum Wage Act 1998 |
| 数据隐私 | [07-数据隐私](./07-数据隐私/) | UK GDPR、Data Protection Act 2018 |
| 金融 | [08-金融](./08-金融/) | Financial Services and Markets Act 2000 (FSMA)、Bribery Act 2010、Money Laundering Regulations 2017 |

---

## 待补充核心法律清单（建议首批 30-50 部）

### 必收 P0（6 部）
1. **Human Rights Act 1998** — 整合 ECHR 进 UK 国内法
2. **Companies Act 2006** — 公司法核心
3. **Sale of Goods Act 1979** — 货物买卖核心
4. **Theft Act 1968** — 盗窃罪核心
5. **UK GDPR + Data Protection Act 2018** — 数据保护（Brexit 后核心）
6. **Equality Act 2010** — 反歧视核心

### 高优先级 P1（12-15 部）
7. Bill of Rights 1689（历史宪法性）
8. Constitutional Reform Act 2005
9. Scotland Act 1998（devolution）
10. Consumer Rights Act 2015
11. Contracts (Rights of Third Parties) Act 1999
12. Partnership Act 1890
13. Fraud Act 2006
14. Sexual Offences Act 2003
15. Offences Against the Person Act 1861
16. Senior Courts Act 1981
17. Copyright, Designs and Patents Act 1988
18. Patents Act 1977
19. Trade Marks Act 1994
20. Employment Rights Act 1996
21. National Minimum Wage Act 1998
22. Financial Services and Markets Act 2000 (FSMA)
23. Bribery Act 2010

### 中优先级 P2（10 部）
24. Freedom of Information Act 2000
25. Modern Slavery Act 2015
26. Proceeds of Crime Act 2002
27. Criminal Justice Act 2003
28. Mental Capacity Act 2005
29. Safeguarding Vulnerable Groups Act 2006
30. Coroners and Justice Act 2009
31. Investigatory Powers Act 2016
32. Sanctions and Anti-Money Laundering Act 2018
33. Online Safety Act 2023
34. Economic Crime and Corporate Transparency Act 2023

---

## 文件命名约定

- **成文法**：`<Short Title> Act <Year>.md`，如 `Companies Act 2006.md`
- **条例**：`<Short Title> Regulations <Year>.md`，如 `Money Laundering Regulations 2017.md`
- **历史性宪法性法律**：`<Short Title> <Year>.md`，如 `Bill of Rights 1689.md`
- **普通法判例**：不在本目录收录，归入 law-cases/

---

## frontmatter 示例（UK）

```yaml
---
id: ukpga-2006-46
title: Companies Act 2006
LinkTitle: Companies Act 2006 (UK)
file: ukpga_20060046_en.pdf
author: UK Parliament
date: '2006-11-08'
publication_date: '2006-11-08'
effective_date: '2008-10-01'
status: 有效
group: Public General Act
categories:
  - 民商法
  - 公司法
  - 英格兰与威尔士
tags:
  - Parliament
  - UK
  - Companies
  - Corporate Law
years:
  - 2006
  - 2024
keywords:
  - company
  - director
  - shareholder
  - limited liability
urls:
  - https://www.legislation.gov.uk/ukpga/2006/46/contents
jurisdiction: UK
region: England-Wales
source_code: c. 46
chapter: 46
---
```

注：legislation.gov.uk 的 `chapter`（缩写 c.）编号是 UK 议会立法的稳定标识。

---

*本骨架于 2026-06-26 建立。法规正文待补充。*
