# 案例元数据规范（metadata_schema）

> 目的：统一案例信息字段，便于后续检索、筛选和自动化维护。

## 一、推荐字段

| 字段 | 含义 | 示例 |
|---|---|---|
| case_id | 案例编号 | `C-V-001` |
| case_name | 案例名称 | 于海明正当防卫案 |
| domain | 领域 | 刑事 / 民商事 / 行政 |
| procedure_stage | 关键程序 | 一审 / 二审 / 再审 / 死刑复核 |
| court_level | 法院层级 | 基层 / 中级 / 高级 / 最高 |
| core_issue | 核心争点 | 正当防卫限度 |
| legal_basis | 核心法依据 | 《刑法》第二十条 |
| source_level | 来源级别 | 一级官方 / 二级平台 / 三级媒体 |
| source_link | 来源链接 | `https://...` |
| verified_at | 核验日期 | `2026-04-03` |
| tags | 标签 | `正当防卫, 证据规则` |

## 二、最小必填集（MVP）

- `case_id`
- `case_name`
- `domain`
- `core_issue`
- `source_level`
- `source_link`

## 三、维护建议

- 新增案例时，至少补齐最小必填集。
- 高关注案例应补齐全部字段。
- 每季度抽样复核 `source_link` 的可访问性和有效性。
