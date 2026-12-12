# 顶层重组 2026-12-13（归档）

将根目录的 01–08 支柱级目录重组为分层结构，并把技能、职业内容、书系、参考材料、维护材料与站点收纳到各自顶层目录。全部移动使用 `git mv`；链接按“文件新旧位置”上下文重写（相对链接重新计算相对路径，根相对链接重映射前缀）。

## 移动映射

| 原位置 | 新位置 |
|---|---|
| `01-智慧传统` … `06-临床专题` | `wiki/01-…` … `wiki/06-…` |
| `07-行业观察` | `industry/07-行业观察` |
| `08-跨领域研究` | `research/08-跨领域研究` |
| `置顶-身心充电宝` | `wiki/02-心智心理/冥想/直接认知冥想课程/02-Course2-导师/身心充电宝` |
| `技能/` 目录与散落 `*Skill.md`（45 文件） | `skills/`（按原支柱路径分模块） |
| `skills-index.md`、`skills-lock.json` | `skills/INDEX.md`、`skills/skills-lock.json` |
| `高性价比人生指南` | `book/高性价比人生指南` |
| `规范/`、`Tools/`、`cross-references.md`、`PRODUCT.md` | `maintaining/` 下 |
| `Tools/data`、`Tools/qa-corpus`、`Tools/output` | `reference/data`、`reference/qa-corpus`、`reference/output` |
| `学习路径/`、`项目/` | `reference/学习路径/`、`reference/项目/` |
| `Web/` | `app/Web/` |
| `GTM/` | `gtm/` |
| 职业相关内容 16 个目录 | `career/`（按原支柱路径分模块） |
| 根目录 `INDEX.md`、`焦虑专题索引.md` | `wiki/` 下 |
| （新增） | `AGENTS.md`、`playground/` |

## 验证

- 链接改写 25,175 处（相对重算 24,910 / 根相对 264 / 文本映射 1）；正文路径 5,559 处
- 迁移后回归审计：0 条“迁移前有效、迁移后失效”；verify 覆盖 35,484 条链接 0 回归
- 修复阶段：1,065 条被纯文本规则误加前缀的链接已还原；1,299 处 `[规范/…]` 显示文字更新为 `maintaining/规范/`
- CI 门禁：`ci_lint_metadata.py` 与 `ci_check_links.py` 在 156 个变更 md 上通过（同时修复检查器不解析 URL %-编码的问题）
- 历史归档（`Tools/reports`、`Tools/plans`、`qa-corpus`、`book/audits/deepening_2026-12-01/source_archive`、`book/audits/baseline_2026-11-24`）只移动、不改写

## 复跑（仅供审计参考，仓库已是重组后状态）

```bash
python3 restructure.py plan    <repo>   # 打印移动清单
python3 restructure.py dry-run <repo>   # 只读模拟（迁移前）
python3 restructure.py resume  <repo>   # 断点续跑（迁移中）
python3 restructure.py verify  <repo>   # 事后校验
```

`snapshot.json` 为迁移前全量文件清单（5,398 项），用于新旧路径反查；`post_patch.py` 为脚本适配补丁，`repair.py` 为链接修复脚本。
