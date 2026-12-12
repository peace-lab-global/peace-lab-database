# AGENTS.md — Peace Lab Database

多维度身心疗愈与个人进化知识库，公开仓库，许可 CC BY-NC-SA 4.0。本文件只写会改变 Agent 默认行为的约定；完整标准见 `maintaining/规范/`。

## 仓库地图

| 路径 | 放什么 |
|---|---|
| `wiki/01-智慧传统/` … `wiki/06-临床专题/` | 六大知识支柱（顶层 L1 不可新增） |
| `industry/07-行业观察/`、`research/08-跨领域研究/` | 行业观察、跨领域研究 |
| `skills/` | Agent Skills 技能文档；注册表为 `skills/INDEX.md` |
| `career/` | 疗愈与文艺职业内容（按原支柱路径分模块） |
| `book/` | 书系（七书 + 精力/公益/高性价比人生指南）；书系契约见 `book/SERIES_CONSTRAINTS.md` 与 `book/EVIDENCE_GUIDE.md` |
| `reference/` | 学习路径、项目策划、生成数据（`data/`）、QA 语料（`qa-corpus/`） |
| `maintaining/` | `规范/`（标准与政策）、`Tools/`（脚本与报告）、`cross-references.md`、`PRODUCT.md` |
| `gtm/`、`app/Web/` | GTM 落地页；docsify 文档站、可视化与品牌资源 |
| `playground/` | 实验目录 |

新建内容先确认归属支柱：判定树见 `maintaining/规范/TAXONOMY.md`；每个含 2+ 子项的目录必须有 `INDEX.md`，并在上级 INDEX 登记。

## 硬约束

- 第三方书籍全文不入库（公开仓库）：只放笔记、引用与来源链接。
- 临床内容必须保留免责声明与危机资源链接：模板 `maintaining/规范/DISCLAIMER_TEMPLATE.md`，资源 `maintaining/规范/CRISIS_RESOURCES.md`。
- 跨域重复内容用链接与 `cross_refs` 表达，不复制文件：规则见 `maintaining/规范/MIRROR_POLICY.md`。
- frontmatter 的 `cross_refs` 由 `cross-ref-generator.py` 生成，不手改。
- 生成物不手改：`app/Web/docs/_sidebar.md`、`reference/data/content_index.json`、README 统计段、`book/audits/rendered_*.html` 均由脚本生成。

## 定义完成 (Definition of Done)

新增、移动或删除内容文件后，在仓库根目录执行：

```bash
git -c core.quotepath=false diff --name-only --diff-filter=ACM HEAD -- '*.md' > changed_files.txt
python3 maintaining/Tools/scripts/ci_lint_metadata.py
python3 maintaining/Tools/scripts/ci_check_links.py
rm changed_files.txt
```

两条脚本与 `.github/workflows/quality-gate.yml` 一致：校验变更文件的 frontmatter 与新增断链。frontmatter schema、命名规则与提交检查清单见 `maintaining/规范/CONTRIBUTING.md`。

## 常用命令

| 任务 | 命令 |
|---|---|
| 重建 docsify 侧边栏 | `python3 maintaining/Tools/scripts/generate_sidebar_flat.py` |
| 重建知识库浏览器索引 | `python3 maintaining/Tools/tools/content_index_builder.py` |
| 结构审计 | `python3 maintaining/Tools/scripts/structural_audit.py` |
| 全库链接检查 | `python3 maintaining/Tools/scripts/repo_check_links.py` |

## 工作区注意

- `book/` 常有并行会话未提交的修改：编辑前先 `git status`，只改自己的文件，不 `checkout`/`reset`/批量 `add` 他人的改动。
- 文档站为 docsify：入口 `app/Web/docs/index.html`，`basePath: '/'`；markdown 中的根相对链接以仓库根为基准（如 `/wiki/02-心智心理/...`）。
