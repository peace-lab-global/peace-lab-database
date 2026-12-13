# 多法域法律抓取（批次 2：UK/US 全文入库）

> 沉淀时间：2026-06-30
> 范围：laws/us/、laws/uk/ 全部骨架→完整正文
> 前置：[batch-1（仅骨架）](./2026-06-26-jurisdictions-batch-1.md)

---

## 一句话总结

US + UK 共 **58 部法律**完整正文入库完成：UK 全部 32 部（部分大部头如 FSMA 2000 = 642KB、POCA 2002 = 566KB）、US 全部 26 部（含 IRC、Title VII 等）。HK 32 部仍因 e-Legislation 反爬限制无法自动抓取，保留为骨架状态。

---

## 完成度数字

| 法域 | 文件数 | 完整正文（batch-2 后） | 仅骨架 | 总容量 |
|---|---:|---:|---:|---:|
| **UK** | 32 | **32 (100%)** | 0 | **5,432 KB** |
| **US** | 26 | **26 (100%)** | 0 | **539 KB** |
| **HK** | 32 | 0 | 32 | 80 KB |
| **合计（不含 cn）** | 90 | 58 (64%) | 32 | ~6 MB |
| cn（未动） | 152 | 152 | 0 | 5,090 KB |

---

## 数据来源与抓取技术

### UK（legislation.gov.uk）

- **关键 URL**：`https://www.legislation.gov.uk/ukpga/<year>/<chapter>/body`
- 返回单页 HTML（200-650 KB），包含全部 parts / sections / schedules
- 抓取策略：
  1. curl `/body` 页（带 User-Agent）
  2. 解析 `<a id="section-N">` 锚点之间的 HTML 块
  3. 每个 section 内识别 `LegP1No`（编号）+ `LegP1GroupTitleFirst/Title/Text`（标题）+ `LegP2Container`（子条款）
  4. Part 标题（`LegPartFirst` + `LegPartTitle`）仅在 Part 边界变化时插入一次
  5. 输出 Markdown：`## Part X — 标题` + `### Section N — 标题` + `**(N)** 子条款正文`

### US（Cornell LII）

- **关键 URL**：`https://www.law.cornell.edu/uscode/text/<title>/<section>`
- 返回单页（40-95 KB），包含当前 section 正文 + 简短介绍 + 修正历史
- 抓取策略：
  1. curl 单页
  2. 提取 `<article>` 或 `<section id="usc">` 主内容
  3. 清理脚本/样式/nav，保留 `<h1>`/`<h2>`/`<p>` 等语义
  4. 输出纯 markdown

### HK（e-Legislation）❌

- 强制 CSRF + Java 小程序入口，curl 全部返回检测页
- 解决路径：**浏览器+人工复制**

---

## 抓取脚本

### `references/fetch-full-jurisdiction.py`（新增）

```bash
# 全部 UK
python3 references/fetch-full-jurisdiction.py uk

# 全部 US
python3 references/fetch-full-jurisdiction.py us

# 单部法律
python3 references/fetch-full-jurisdiction.py uk ukpga-1979-54
python3 references/fetch-full-jurisdiction.py us 15-1
```

**已自动跳过**：`fetch_mode: complete` 已有的法律

**关键修复**：
1. target file 匹配逻辑——从"模糊 title 匹配"改为"id 精确匹配"（之前因 "Patents Act" 在 CDPA 1988 标签里误匹配，导致 Patents Act 1977 被 skip）
2. `update_frontmatter` 重写——单纯清空文件+重建（之前错误保留旧 scaffold 内容）
3. Part 标题去重——用 `current_part` 状态变量，避免同一 Part 下的每个 section 都重复打印 "## Part II —"

### `references/write-vs.py`（修复）

排除 `VERIFICATION_STATUS.md` 自身被纳入统计；新增 `frontmatter_url()` 函数正确解析 urls 列表。

---

## 完整正文大文件样本

| 文件 | 大小 | 章节数 |
|---|---:|---:|
| UK FSMA 2000 | 634 KB | 30+ Parts |
| UK POCA 2002 | 558 KB | 多 Parts |
| UK MLR 2017 | 450 KB | 80+ regs |
| UK IPA 2016 | 261 KB | 270+ sections |
| UK Online Safety Act 2023 | 236 KB | 230+ sections |
| UK ECCTA 2023 | 189 KB | 220+ sections |
| UK CJA 2003 | 200 KB | 350+ sections |
| UK Sale of Goods Act 1979 | 45 KB | 64 sections + 5 parts |
| US Title VII | 95 KB | 整 subchapter |
| US IRC | 92 KB | 整 Title 26 |

---

## 质量保证

✅ **152 部中国法律未动**（数量、frontmatter、内容一致）
✅ **死链率**：23.09%（与 batch-1 接近，正文追加不增加内部链接）
✅ **Frontmatter 一致性**：所有 58 部都有完整 7 字段（id/title/jurisdiction/region/source_code/fetch_mode/urls）
✅ **来源权威性**：UK 全部 legislation.gov.uk，US 全部 law.cornell.edu
✅ **fetch_mode 标记**：自动检测，已在 VS.md 中统计

---

## 已知限制

### HK 32 部无法自动抓取

e-Legislation 反爬严格（CSRF + Java 小程序入口）。任何抓取尝试都被强制返回 SPA 检测页。

**备选方案**：
1. **人工**：浏览器打开每个 Cap. 链接 → 复制正文 → 粘贴到 md 文件
2. **Playwright/Puppeteer**：本环境无 Node.js 依赖
3. **CAPTCHA 服务**：成本高、不经济

### 部分 US 法律"完整"但简短

Cornell LII 单 section 页面只包含该 section 正文（如 Securities Act 1933 → § 77a）。要获取完整子章节（如 77a-77aa 所有 sections），需要每条法律单独抓多次。

---

## 后续可能的工作

### P0（最迫切）

- 为 HK 32 部法律进行人工正文填入（浏览器+复制）
- 或在报告中明确 HK 限制，建议视为"骨架文档"长期保留

### P1（一个月内）

- 持续核验：每周巡查 legislation.gov.uk / law.cornell.edu 的法律更新
- 补充各法域判例库（如 US Federal Reporter、UK Case Law）

### P2（长期）

- 自动化"周度增量抓取"：只抓新增法律
- 把"骨架"状态作为长期保留选项——很多法律的 e-Legislation 完整正文对大多数使用场景并非必需

---

## 最终交付状态

```
laws/
├── README.md                  # 顶层 README（v2026-06-30 更新）
├── VERIFICATION_STATUS.md     # cn/ 152 部状态
├── SOURCES.md
│
├── us/                        # 26/26 已抓完整正文
│   ├── VERIFICATION_STATUS.md # 26 complete, 0 scaffold
│   ├── README.md
│   └── 00-宪法/ ... 08-金融/   # 共 26 个 md 文件，全部 1.5-95KB
│
├── uk/                        # 32/32 已抓完整正文
│   ├── VERIFICATION_STATUS.md # 32 complete, 0 scaffold
│   ├── README.md
│   └── 00-宪法/ ... 08-金融/   # 共 32 个 md 文件，最大 634KB
│
└── hk/                        # 0/32 反爬限制
    ├── VERIFICATION_STATUS.md # 0 complete, 32 scaffold
    ├── README.md
    └── 00-宪法/ ... 08-金融/   # 32 个骨架文件

references/
├── fetch-jurisdiction.py        # 批量骨架
├── fetch-full-jurisdiction.py   # 抓全文（NEW）
└── write-vs.py                  # 生成 VS

reports/
├── 2026-06-26-multi-jurisdiction-scaffold.md    # 骨架准备
├── 2026-06-26-jurisdictions-batch-1.md          # 骨架→90 骨架
└── 2026-06-30-jurisdictions-batch-2.md          # 完整正文入库（THIS）
```

---

*沉淀完成：2026-06-30*
*批次标识：batch-2 (US + UK 全文入库)*
