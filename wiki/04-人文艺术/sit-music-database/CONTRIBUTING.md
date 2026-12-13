# 贡献指南（CONTRIBUTING）

感谢参与 sit-music-database。本指南规定新增/修订文档的规范，确保 1,300+ 篇内容的一致性与可维护性。

> 一句话原则：**先看模板，再填字段，最后过校验。**

---

## 一、新增文档流程（三步）

### 1. 选对模板

按文档类型从 [`_templates/`](./_templates/) 选模板复制：

| 文档类型 | 模板 |
|:---|:---|
| 作曲家/演奏家/指挥家/艺人传记 | `person-template.md`（或更细分的 `composer-` / `conductor-` / `artist-profile-` 等） |
| 乐器 | `instrument-template.md` |
| 乐理/技术理论 | `theory-template.md` |
| 音乐史/断代/流派 | `history-template.md` |
| 音乐科技/设备/软件 | `technology-template.md` |
| 唱片厂牌/音乐节/机构 | `label-` / `festival-` / `festival-overview-template.md` |
| 纪录片评介 | `documentary-profile-template.md` |
| 歌单 | `playlist-template.md` |
| 索引/导航页 | `collection-index-template.md` |

### 2. 填全必填字段

每篇文档顶部 YAML front-matter **必须**包含 6 个必填字段（见 [`_meta/content-schema.md`](./_meta/content-schema.md)）：

```yaml
---
title: "文档标题（中英对照为佳）"
module: "04-Musicology/03-World-Music"   # 必须与文件所在目录路径一致
category: "history"                        # 只能取下方合法值
difficulty: "intermediate"                 # 只能取下方合法值
tags:                                      # 多行列表形式，至少 1 个
  - 标签1
  - 标签2
last_updated: "2026-06-22"                 # YYYY-MM-DD
related:                                    # 可选，但强烈建议
  - "./相邻文档.md"
---
```

**合法取值（严格遵守，不要自创）**：

| 字段 | 合法值 |
|:---|:---|
| `category` | `instrument` `theory` `history` `pedagogy` `technology` `industry` `foundation` `person` `label` `documentary` `event` |
| `difficulty` | `beginner` `intermediate` `advanced` `expert`（单值，勿写 `beginner|intermediate` 这种列表） |

### 3. 过校验

提交前必须运行校验脚本，确保不引入新的死链或字段缺失：

```bash
python3 scripts/validate.py            # 摘要 + 前 N 条明细
python3 scripts/validate.py --verbose  # 全部明细
python3 scripts/validate.py --quiet    # 仅数字，CI 用
```

退出码 `0` = 通过，`1` = 有 ERROR 必须修复。WARNING（如 category 漂移）不阻断，但建议清理。

---

## 二、目录与编号规范

### 双层编号体系（重要）

- **顶层模块** `00–11`：按学科逻辑顺序。
- `12`、`13` **保留**给 `04-Musicology` 内部的流行音乐子模块（`12-East-Asian-Popular-Music`、`13-Chinese-Language-Popular-Music`），因此顶层学院模块从 `14` 起（`14-Jazz-School` / `15-Rock-School`）。
- 这不是缺漏，是刻意的双层编号。

### 文件名

- 用小写英文 + 横线：`tibetan-buddhist-chanting.md` ✓
- **不要**用空格、中文、下划线、大写（`Tibetan_Chanting.md` ✗）
- macOS 复制产生的 `xxx 2.md` 必须合并删除

### 目录名

- 形如 `NN-English-Name`（编号-英文短横线名）
- 新增子目录后必须在 [`_meta/taxonomy.yaml`](./_meta/taxonomy.yaml) 注册

---

## 三、交叉引用规范

- 用**相对路径**：`[文字](./相邻文档.md)` ✓
- 不要用绝对路径或外部链接做内部跳转
- 新增文档后，在相关的 `related:` 字段和上级 README/INDEX 中**双向**建立链接
- 引用尚未创建的文档会触发死链告警——这些是"待创作"标记，记录在 [`docs/pending-deadlinks-2026-06.md`](./docs/pending-deadlinks-2026-06.md)，**不要盲目删除**

---

## 四、提交信息规范（Conventional Commits）

提交信息用以下前缀，便于回溯：

| 前缀 | 用途 | 示例 |
|:---|:---|:---|
| `feat:` | 新增文档/功能 | `feat: 新增唯识与声音专题` |
| `fix:` | 修复错误（死链、字段、错字） | `fix: 修复 4 篇文档缺失 last_updated` |
| `refactor:` | 重构/重命名/结构调整 | `refactor: 14-Classical-Record-Labels → 16-` |
| `docs:` | 仅文档/报告 | `docs: 新增项目整体评估报告` |
| `chore:` | 构建/工具/杂项 | `chore: 清理 web/dist 出 git 跟踪` |

❌ 避免无信息量的 `update`、`fix typo` 等笼统提交。

---

## 五、内容质量底线

1. **事实准确**：人名、年代、作品号、术语必须有据可查；不确定时标注"待考"。
2. **术语规范**：中外文术语对齐 [`_meta/glossary.yaml`](./_meta/glossary.yaml)。
3. **区分原意与解读**：当代作品的哲学关联若为后人解读，必须明确标注"解读视角"，勿冒充作者原意。
4. **交叉引用**：每篇至少 1 条到相关文档的链接，构建知识网络。

---

## 六、构建产物

- `web/dist/` 是 Astro 构建产物，已加入 `.gitignore`，**不要提交**。
- 如本地误把 dist 加进跟踪，用 `git rm -r --cached web/dist/` 移出（不删磁盘文件）。
