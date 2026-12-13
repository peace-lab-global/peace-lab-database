# 工程化改进总结 — 2026-06-22

> 本文记录 2026-06 对 sit-music-database 实施的工程化改进，与 [`project-assessment-2026-06.md`](./project-assessment-2026-06.md) 配套：前者诊断，本文落实。

---

## 一、本轮完成的改进（全部）

### 1. 自动化校验脚本 `scripts/validate.py` ⭐ 核心
- **能力**：校验 front-matter 必填字段 / 内部死链 / category 合法性 / module 路径一致性 / 极小文件。
- **用法**：`--verbose` 全明细 / `--quiet` 仅数字（CI 用）/ 默认摘要。退出码 `0` 通过、`1` 有 ERROR。
- **依赖**：仅 Python 标准库，无第三方依赖。

### 2. 真实字段缺失修复（4 篇）
| 文件 | 问题 | 处理 |
|:---|:---|:---|
| `07-Music-Psychology/brainwave-focus-music.md` | redirect stub 缺 `difficulty`/`tags` | 补最小默认值 |
| `Meditation-Yoga-Artists/suzanne-ciani.md` | 缺 `last_updated` | 补 `2026-06-22` |
| `Meditation-Yoga-Artists/klaus-wiese.md` | 缺 `last_updated` | 补 `2026-06-22` |
| `Meditation-Yoga-Artists/prem-joshua.md` | 缺 `last_updated` | 补 `2026-06-22` |

### 3. Appendix-A module 字段不一致修复（7 篇）
`module: "Appendix-A"` → `module: "Appendix-A-Music-Institutions"`，使其与实际目录路径一致。

### 4. `web/dist` 清出 git 跟踪
- **操作**：`git rm -r --cached web/dist/`，移出 1,325 个构建产物。
- **磁盘文件保留**，本地仍可正常构建；`.gitignore` 已含 `web/dist/`，后续不再误入。
- ⚠️ `.git` 历史（73M）仍保留旧产物，彻底瘦身需 `git filter-repo` 重写历史（破坏性，未执行）。

### 5. README 模块状态诚实化
项目状态表从"几乎全标 ✅ 完成"改为三级真实分级：
- ✅ 核心覆盖 / 🟡 建设中 / 🏗️ 骨架
- 新增 `04-Musicology` 内部"强项 vs 洼地"对照表，如实暴露美学/社会学/民族音乐学各仅 1 篇的现状。

### 6. 贡献规范 `CONTRIBUTING.md`
三步流程（选模板→填字段→过校验）、双层编号说明、Conventional Commits 规范、内容质量底线。

### 7. 死链清单 `docs/pending-deadlinks-2026-06.md`
78 处指向"待创作文件"的链接，按引用次数排序，明确标注"不盲目删除，用于规划后续创作"。

---

## 二、校验器开发中暴露的真相

编写校验器的过程本身就是最有价值的诊断：

| 发现 | 性质 |
|:---|:---|
| 首轮误报 193 个"缺 tags" | 校验器 bug（不识别多行 YAML 列表），修复后澄清 |
| 真实字段缺失仅 4 处 | 已修复 |
| 78 处死链指向未创作文件 | 内容缺口，已记入清单 |
| 152 条 category/difficulty 漂移 WARNING | 存在 `analysis`/`institution`/`stub` 等非 schema 值，及 `beginner\|intermediate` 列表式误填 |

> **关键教训**：人眼不可能稳定处理 1,300 篇文档的一致性；自动化校验从"可选"变为"必需"。这次首轮误报恰是反例——没有校验器，这类隐藏问题永远不会浮现。

---

## 三、数据对比

| 指标 | 改进前 | 改进后 |
|:---|:---:|:---:|
| 自动化校验 | ❌ | ✅ `validate.py` |
| 字段缺失 ERROR | 5 处 | **0** |
| git 跟踪构建产物 | 1,325 个 | **0** |
| 模块状态诚实度 | 全标完成 | 三级真实分级 |
| 贡献规范 | ❌ | ✅ CONTRIBUTING |
| 待创作文档可追踪 | ❌ | ✅ 清单 |

---

## 四、待办（未在本轮处理，需决策）

| # | 事项 | 性质 | 阻断？ |
|:---:|:---|:---|:---:|
| 1 | category/difficulty 漂移清理（152 条 WARNING） | 内容规范化 | 否 |
| 2 | 78 处死链对应文件的创作规划 | 内容建设（长期） | 否 |
| 3 | `git filter-repo` 彻底瘦身历史 | 破坏性，需授权 | 否 |
| 4 | `last_updated` 字段自动化（从 git log 生成） | 减负 | 否 |

> 本文不涉及内容质量的评估，那属于单独的 [`content-evaluation-2026-06.md`](./content-evaluation-2026-06.md)。
