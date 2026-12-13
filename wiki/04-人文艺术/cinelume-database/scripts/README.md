# Cinelume Database — 工具脚本

本目录存放用于构建、修复、维护知识库的 Python 脚本。脚本仅依赖 Python 3.8+ 标准库，无需安装第三方包。

---

## 活跃脚本（Active）

| 脚本 | 用途 | 运行方式 |
|------|------|----------|
| `add_internal_links.py` | 为核心模块（00–09）追加"相关概念"内链区段，把孤立文档织成知识网络。映射表硬编码在脚本 `RELATED` 字典中。 | `python3 scripts/add_internal_links.py` |
| `fix_template_errors.py` | 修复信息卡的恐怖模板串用错误：①`主题与孤独感分析`→`主题分析`；②移除通用恐怖模板话术；③清理空的 `##` 标题行。幂等可重复运行。 | `python3 scripts/fix_template_errors.py [--dry-run]` |
| `fix_film_list_quality.py` | 修信息卡质量问题：移除"相关推荐"中的自我引用、合并重复标题块。 | `python3 scripts/fix_film_list_quality.py` |
| `extract_titles.py` | 从全项目抽取影视标题，生成 `标题提取报告.md`。 | `python3 scripts/extract_titles.py` |
| `filter_titles.py` | 过滤 `extract_titles.py` 的结果，仅保留真实影视标题。需先运行 `extract_titles.py`。 | `python3 scripts/filter_titles.py` |
| `extract_films_precise.py` | 精确版标题提取（从文件名、H1、推荐片单、恐怖片单多源汇总）。 | `python3 scripts/extract_films_precise.py` |
| `check_integrity.py` | 仓库完整性检查（断链/副本工件/非ASCII文件名/占位符/平台断言），供 CI 与本地使用，发现错误时退出码 1。 | `python3 scripts/check_integrity.py` |
| `fix_watch_availability.py` | 将未核实的平台可用性表格替换为保守措辞块。幂等。 | `python3 scripts/fix_watch_availability.py [--dry-run]` |
| `generate_film_list_index.py` | 自动生成 `11-片单/README.md` 全量索引（从 H1 提取中英文名/年份，按字母分组）。新增/删除卡片后重跑即可。 | `python3 scripts/generate_film_list_index.py` |

### 常用流程

**首次内容修复**（按顺序）：

```bash
python3 scripts/fix_template_errors.py --dry-run   # 预览
python3 scripts/fix_template_errors.py              # 执行
python3 scripts/fix_film_list_quality.py            # 修自我推荐等
```

**新增或删除信息卡后**（重建索引 + 完整性检查）：

```bash
python3 scripts/generate_film_list_index.py
python3 scripts/check_integrity.py
```

**重建内链**（当核心模块新增文件后）：

```bash
python3 scripts/add_internal_links.py
```

---

## 专题子目录

- `tww/` — 《白宫风云》(The West Wing) 专题的剧集数据抓取、元数据修复与校验脚本（一次性专题工具，非通用）。
- `reports/` — 历次质量审计与修复的报告存档（md / json）。
- `data/` — 剧集分集数据等脚本输入文件。
- `archive/` — 历史迭代遗留脚本，见下节。

---

## 归档脚本（archive/）

`archive/` 目录保存**历史迭代遗留**的卡片生成与批量更新脚本，已被更简洁的实现取代或为一次性使用。保留以备追溯，**不建议直接运行**（其输出目录假设可能与现状不符）。

| 归档脚本 | 说明 | 取代者 |
|----------|------|--------|
| `batch_update_v3/v4/v5.py` | 早期批量更新卡片的多版本迭代 | `fix_template_errors.py` + `fix_film_list_quality.py` |
| `update_film_cards.py` + `batch2/3/4.py` | 分批丰富卡片元数据 | 同上 |
| `generate_film_cards.py` | 卡片生成基础库 | — |
| `generate_analysis_cards.py` | 为影评文件生成对应卡片 | — |
| `generate_horror_cards.py` | 从恐怖片单生成卡片 | — |
| `generate_missing_cards.py` / `_v2.py` | 补全缺失卡片（两版） | — |
| `fix_cards.py` | 早期一次性修复脚本 | `fix_template_errors.py` |
| `fill_recommendations_20260727.py` | 2026-07 批量补实"相关推荐"占位符（已执行完毕） | — |

---

## 约定

- 所有脚本以仓库根目录为工作目录运行（`python3 scripts/xxx.py`）。
- 修改类脚本一律支持 `--dry-run` 预览（至少 `fix_template_errors.py` 支持，其余建议补齐）。
- 修改类脚本应**幂等**——重复运行不产生副作用。
- 新增脚本请在本 README 登记。
