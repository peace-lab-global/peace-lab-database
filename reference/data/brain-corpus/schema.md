---
title: "数据模型说明"
version: "1.0.0"
---

# Brain DB 数据模型

## BrainDomain — 知识领域

```
fundamentals | attention | memory | decision | creativity |
emotion | stress | sleep | learning | collaboration | pathology
```

| 领域 ID | 中文名 | 英文名 | 图标 |
|---------|--------|--------|------|
| fundamentals | 大脑基础 | Brain Basics | 🧠 |
| attention | 注意力管理 | Attention | 🎯 |
| memory | 记忆技巧 | Memory | 💾 |
| decision | 决策优化 | Decision | ⚖️ |
| creativity | 创造力激发 | Creativity | 💡 |
| emotion | 情绪管理 | Emotion | 💚 |
| stress | 压力管理 | Stress | 🌊 |
| sleep | 睡眠与大脑 | Sleep | 🌙 |
| learning | 学习科学 | Learning | 📖 |
| collaboration | 团队脑科学 | Team Brain | 🤝 |
| pathology | 神经病理锚点 | Clinical Anchors | 🏥 |

## BrainKnowledgeCard — 知识卡片

每张知识卡片包含以下字段：

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 唯一标识符 |
| domain | BrainDomain | 所属领域 |
| title | string | 中文标题 |
| titleEn | string | 英文标题 |
| summary | string | 中文精炼概述（用于导图节点） |
| summaryEn | string | 英文精炼概述 |
| detail | string | 中文详细内容（用于侧边栏展示） |
| detailEn | string | 英文详细内容 |
| references | string[] | 科学依据来源 |
| tips | string[] | 中文实用建议 |
| tipsEn | string[] | 英文实用建议 |
| relatedCards | string[] | 关联知识卡片 ID |
| difficulty | `beginner` / `intermediate` / `advanced` | 难度级别 |
| icon | string | 图标 emoji |

## LearningPath — 学习路径

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 唯一标识符 |
| name | string | 中文名称 |
| nameEn | string | 英文名称 |
| description | string | 中文描述 |
| descriptionEn | string | 英文描述 |
| icon | string | 图标 emoji |
| cardIds | string[] | 按顺序排列的知识卡片 ID |
| estimatedMinutes | number | 预计学习时长（分钟） |

## PlatformMode — 平台模式

```
brainpedia | mindmap | focus | assess
```

- **brainpedia**: 脑科学百科 — 左侧百科面板 + 右侧思维导图
- **mindmap**: 思维导图 — 原有全幅思维导图布局
- **focus**: 专注训练 — 专注力计时器全屏界面
- **assess**: 脑力测评 — 脑力测评工具界面

## AIAction — AI 操作类型

### 通用操作
| 操作 | 中文名 | 说明 |
|------|--------|------|
| expand | 展开子节点 | AI 为当前节点生成子主题 |
| refine | 精炼内容 | 优化当前节点的文字表述 |
| reorganize | 重新整理 | 对子节点进行分类、合并、排序 |
| summarize | 总结归纳 | 将子树压缩为精炼摘要 |
| brainstorm | 自由发散 | 自由联想式创意扩展 |

### 脑科学专属操作
| 操作 | 中文名 | 说明 |
|------|--------|------|
| explain | 脑科学解读 | 从脑科学角度解读当前主题 |
| apply | 实践建议 | 生成脑科学实践建议 |
| quiz | 自测题 | 生成脑科学自测题巩固知识 |
