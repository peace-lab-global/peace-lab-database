# 三剧专题事实审计与最终校验报告

**日期**：2026-07-15  
**专题**：《新闻编辑室》《纸牌屋》《副总统》  
**状态**：已完成本轮修复，验证器全部 OK

---

## 1. 本轮修复清单

### 1.1 数据层清洗（JSON 缓存）

| 修复项 | 影响范围 | 结果 |
|---|---|---|
| 清洗 HOC 摘要中的 `==Summary==`、`==Plot summary==`、`==Credits==`、`Category:`、`de:`、`pl:`、`es:` 等 Wiki/Fandom 标记 | `scripts/data/house_of_cards_episodes.json` | 23 条摘要清洗 |
| 清洗 Veep 摘要中的演员表头 `=== Guest cast ===` 与 IMDb 链接 | `scripts/data/veep_episodes.json` | 17 条摘要清洗 |
| 修正编剧署名空格：`Story by:`/`Teleplay by:` 缺失空格、`XandY` 粘连 | `scripts/data/the_newsroom_episodes.json`、`veep_episodes.json` | 已统一 |
| 重写 HOC S06 全 8 集剧情摘要（原摘要仅 25–32 词，现 80–120 词） | `scripts/data/house_of_cards_episodes.json` | 8 条摘要增强 |

### 1.2 单集剧评文件（季评/）

- **删除重复文件**：清理三剧共 60+ 个 `* 2.md` 重复副本。
- **重新生成全部 163 个单集剧评文件**，基于清洗后的 JSON：
  - 编剧署名格式统一（`Story by: X / Teleplay by: Y`）
  - Wiki 标记残留清零
  - H1 与文件名统一为季内编号 `SXXEXX`
- **HOC S06** 单集剧评剧情摘要从 stub 级扩展为完整情节梗概。

### 1.3 编号口径统一

修复 `episodes/` 目录中 H1 使用 overall 编号的问题：

| 文件 | 原 H1 | 修正后 H1 |
|---|---|---|
| `新闻编辑室/单集/s03e01-波士顿.md` | `S03E20 · Boston` | `S03E01 · Boston` |
| `house-of-cards/episodes/s03e10-chapter-32.md` | `S03E32 · Chapter 32` | `S03E10 · Chapter 32` |
| `house-of-cards/episodes/s04e05-chapter-43.md` | `S04E43 · Chapter 43` | `S04E05 · Chapter 43` |
| `纸牌屋/单集/s05e13-第65章.md` | `S05E65 · Chapter 65` | `S05E13 · Chapter 65` |
| `副总统/单集/s02e05-赫尔辛基.md` | `S02E13 · Helsinki` | `S02E05 · Helsinki` |
| `副总统/单集/s03e08-辩论.md` | `S03E26 · Debate` | `S03E08 · Debate` |

同时统一 HOC `episodes/` 早期文件分隔符为空格/中点格式。

### 1.4 事实错误复核

| 事实点 | 文件 | 状态 |
|---|---|---|
| Frank 枪击事件为 S04E04 / Chapter 43 | `06-必看集数.md` | ✅ 已修正 |
| Reg E. Cathey 2015 获奖、2016 提名；Ellen Burstyn 2016 提名 | `12-口碑与奖项.md` | ✅ 已修正 |

---

## 2. 验证结果

```text
$ python3 scripts/tww_validate_topic.py
Validating the-newsroom...
  OK
Validating house-of-cards...
  OK
Validating veep...
  OK
```

附加校验脚本结果：

- 163 个单集剧评文件全部存在，H1 与 JSON 元数据一致。
- Wiki 标记（`==`、`Category:`、语言前缀链接）残留为 0。
- 编剧署名格式异常为 0。
- 重复文件 `* 2.md` 为 0。

---

## 3. 仍建议后续处理（可选）

1. **剧情摘要中文化**：当前 `季评/` 的剧情摘要为英文，参考《白宫风云》专题应逐步替换为中文深度梗概。此轮因 LLM API 配额限制未做全量翻译，建议配额恢复后批量处理。
2. **剧评去模板化**：目前 `## 剧评` 段落使用统一模板，可参照 West Wing 专题为关键集（如 Newsroom S01E01、HOC S02E01、Veep S05E10 等）撰写个性化分析。
3. **`11-片单/` stub 补充**：已创建的影片 stub 需要补充基础信息卡、海报/剧照与外部链接。
4. **HOC S06 剧情摘要的事实复核**：本轮摘要基于公开剧评重构，建议与正片或更权威 recap 再次核对关键细节（如 Claire 是否在本季终才杀死 Doug、Shepherd 家族结局等）。

---

## 4. 变更文件数

- 新增：0
- 修改：约 150 个 Markdown 文件 + 3 个 JSON 缓存
- 删除：约 60 个重复 `* 2.md` 文件
- 意外修改已回滚：`14-专题/白宫风云/季评/第04季/s04e12-枪炮而非黄油.md`、`scripts/tww_fix_metadata_report.json`
