# 归档脚本（Archive）

本目录保存**历史迭代遗留**的卡片生成与批量更新脚本。

## 状态

⚠️ **不建议直接运行**。这些脚本：
- 是早期一次性生成/更新任务的产物，其输入假设、输出目录可能与当前知识库结构不符。
- 已被 `scripts/` 下的活跃脚本（`fix_template_errors.py`、`fix_film_list_quality.py` 等）取代。

## 保留原因

未物理删除，是为了：
1. 保留生成历史可追溯（哪个脚本生成了哪批卡片）。
2. 备查批量生成逻辑（如需复刻类似任务可参考）。

## 清单

| 脚本 | 说明 |
|------|------|
| `batch_update_v3/v4/v5.py` | 卡片批量更新的三个版本迭代 |
| `update_film_cards.py` + `batch2/3/4.py` | 分批丰富卡片元数据 |
| `generate_film_cards.py` | 卡片生成基础库（被其他 generate_* 脚本 import） |
| `generate_analysis_cards.py` | 为影评文件生成对应信息卡 |
| `generate_horror_cards.py` | 从恐怖片观看清单生成卡片 |
| `generate_missing_cards.py` / `_v2.py` | 补全缺失卡片（两个版本） |
| `fix_cards.py` | 早期一次性修复脚本 |

如确认不再需要，可整体删除本目录——所有内容均已在 git 历史中保留。
