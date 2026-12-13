# 香港特别行政区法律（Hong Kong SAR Law）

> 香港特别行政区成文法（ordinances + subsidiary legislation）
> 状态：**骨架已就绪，法规正文待补充**

---

## 范围

香港法律采用"成文法 + 普通法判例"双轨制。**普通法判例沿用英国 + 香港本地判例**。

**重点收录**：
- **Hong Kong Basic Law（基本法）** — 宪法性文件，最高法律效力
- **现行有效的 ordinances**（按 Cap. 章节编号系统）
- **附属法例 subsidiary legislation**（按 Cap. 编号）

**不收录**：
- 普通法判例（归入 law-cases/）
- 已废止但有研究价值的 ordinances（可选作为附录）

---

## 数据来源（权威链接）

| 来源 | 网址 | 覆盖 | 适合场景 |
|---|---|---|---|
| **e-Legislation (HK)** | https://www.elegislation.gov.hk/ | **官方权威**——所有现行 ordinances + 附属法例 | **首选** |
| **Hong Kong e-Justice** | https://legalref.judiciary.hk/ | 案例 | 判例 |
| **Department of Justice** | https://www.doj.gov.hk/ | 法律修订、bilingual text | 官方解释 |
| **Basic Law** | https://www.basiclaw.gov.hk/ | 基本法官方版 | 基本法 |

e-Legislation 提供中英双语 HTML/PDF，**最适合批量抓取**。

---

## 部门法索引

| 部门 | 子目录 | 收录重点 |
|---|---|---|
| 宪法 | [00-宪法](./00-宪法/) | Hong Kong Basic Law |
| 民商法 | [01-民商法](./01-民商法/) | Companies Ordinance (Cap. 622)、Sale of Goods Ordinance (Cap. 26)、Contract Law |
| 刑事 | [02-刑事](./02-刑事/) | Crimes Ordinance (Cap. 200)、Theft Ordinance (Cap. 210)、Offences Against the Person Ordinance (Cap. 212) |
| 司法 | [03-司法](./03-司法/) | District Court Ordinance (Cap. 336)、High Court Ordinance (Cap. 4)、Small Claims Tribunal Ordinance (Cap. 338) |
| 行政 | `04-行政/`（待收录） | Administrative Appeals Board Ordinance (Cap. 442)、HKBORO |
| 知识产权 | [05-知识产权](./05-知识产权/) | Copyright Ordinance (Cap. 528)、Patents Ordinance (Cap. 514)、Trade Marks Ordinance (Cap. 559) |
| 劳动 | [06-劳动](./06-劳动/) | Employment Ordinance (Cap. 57)、Sex Discrimination Ordinance (Cap. 480)、Disability Discrimination Ordinance (Cap. 487) |
| 数据隐私 | [07-数据隐私](./07-数据隐私/) | Personal Data (Privacy) Ordinance (Cap. 486) |
| 金融 | [08-金融](./08-金融/) | Securities and Futures Ordinance (Cap. 571)、Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615) |

---

## 待补充核心法律清单（建议首批 25-35 部）

### 必收 P0（6 部）
1. **Hong Kong Basic Law** — 宪法性文件
2. **Companies Ordinance (Cap. 622)** — 公司法核心（2012 重订）
3. **Crimes Ordinance (Cap. 200)** — 刑事核心
4. **Theft Ordinance (Cap. 210)** — 财产犯罪核心
5. **Personal Data (Privacy) Ordinance (Cap. 486)** — 数据隐私核心
6. **Employment Ordinance (Cap. 57)** — 劳动法核心

### 高优先级 P1（12-15 部）
7. Sale of Goods Ordinance (Cap. 26)
8. Misrepresentation Ordinance (Cap. 284)
9. Control of Exemption Clauses Ordinance (Cap. 71)
10. Unconscionable Contracts Ordinance (Cap. 458)
11. Offences Against the Person Ordinance (Cap. 212)
12. Criminal Procedure Ordinance (Cap. 221)
13. District Court Ordinance (Cap. 336)
14. High Court Ordinance (Cap. 4)
15. Copyright Ordinance (Cap. 528)
16. Patents Ordinance (Cap. 514)
17. Trade Marks Ordinance (Cap. 559)
18. Sex Discrimination Ordinance (Cap. 480)
19. Disability Discrimination Ordinance (Cap. 487)
20. Family Status Discrimination Ordinance (Cap. 527)
21. Race Discrimination Ordinance (Cap. 602)
22. Securities and Futures Ordinance (Cap. 571)
23. Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615)

### 中优先级 P2（8-10 部）
24. Inland Revenue Ordinance (Cap. 112)
25. Stamp Duty Ordinance (Cap. 117)
26. Dangerous Drugs Ordinance (Cap. 134)
27. Gambling Ordinance (Cap. 148)
28. Organized and Serious Crimes Ordinance (Cap. 455)
29. Independent Commission Against Corruption Ordinance (Cap. 204)
30. Police Force Ordinance (Cap. 232)
31. Immigration Ordinance (Cap. 115)
32. Juvenile Offenders Ordinance (Cap. 226)

---

## 文件命名约定

- **Ordinance**：`<Short Title> Ordinance (Cap. <num>).md`，如 `Crimes Ordinance (Cap. 200).md`
- **Sub. Leg.**：`<Short Title> Order (Cap. <num> sub. leg.).md`
- **Basic Law**：`Hong Kong Basic Law.md`
- **双语策略**：因香港法例双语传统，frontmatter 的 `title` 字段可同时记录中英（如 `Crimes Ordinance 罪行條例 (Cap. 200)`）

---

## frontmatter 示例（HK）

```yaml
---
id: cap-200
title: Crimes Ordinance 罪行條例
LinkTitle: Crimes Ordinance (Cap. 200)
file: cap200.pdf
author: Legislative Council of Hong Kong
date: '1972-01-01'
publication_date: '1972-01-01'
effective_date: '1972-01-01'
status: 有效
group: Ordinance
categories:
  - 刑事
  - 香港法
  - 普通罪行
tags:
  - Legislative Council
  - HK
  - Crimes
  - Bilingual
years:
  - 1972
  - 2024
keywords:
  - crime
  - 香港
  - 刑事
  - 罪行
  - 香港法例
urls:
  - https://www.elegislation.gov.hk/hk/cap200
  - https://www.elegislation.gov.hk/eng/cap200
jurisdiction: HK
region: Hong Kong
source_code: Cap. 200
language:
  - zh-Hant
  - en
---
```

注：Cap. 编号是 HK 法例的稳定标识；e-Legislation 同时提供繁体中文与英文版。

---

## 与中国内地法交叉说明

香港法**部分内容与中国内地法（laws/cn/）有交叉**：
- **基本法** 与 cn/ 的宪法、立法法有理论关联
- **数据隐私**（HK PDPO vs PIPL）有比较法价值
- **跨境犯罪**（如毒品、电信诈骗）涉及两地法律协调

本目录重点收录 HK 视角，相关内地法规在 laws/cn/ 中独立保留，**不重复收录**。

---

*本骨架于 2026-06-26 建立。法规正文待补充。*
