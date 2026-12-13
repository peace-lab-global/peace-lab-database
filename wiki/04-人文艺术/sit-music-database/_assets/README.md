---
title: "资产目录说明"
module: "meta"
category: "index"
difficulty: "beginner"
tags: ["资产", "图片", "音频", "乐谱", "Git-LFS"]
last_updated: "2026-06-12"
---

# 资产目录

本目录用于存放音乐知识数据库的媒体资源（音频示例、图片、乐谱）。

## 设计决策

当前版本采用**纯 Markdown 文本优先**策略：

- 核心知识内容全部以 Markdown 形式存储在仓库中，便于版本控制、检索与 AI 训练。
- 媒体资源原则上通过**外部链接**引用，避免仓库体积膨胀。

| 资源类型 | 当前策略 | 推荐外部来源 |
|----------|----------|--------------|
| 音频示例 | 外部链接 | YouTube、Spotify、Bandcamp、Niconico、Apple Music |
| 图片/图表 | 外部链接或内联 base64 | Wikimedia Commons、Unsplash、自建图床 |
| 乐谱 | 外部链接 | IMSLP、SheetMusicPlus、MuseScore |

## 目录结构

```
_assets/
├── audio-examples/     # 音频示例（当前未存放实际文件）
├── images/
│   ├── diagrams/       # 图表、流程图（当前未存放实际文件）
│   └── instruments/    # 乐器图片（当前未存放实际文件）
└── scores/
    └── examples/       # 乐谱示例（当前未存放实际文件）
```

## 当前状态

- 所有子目录目前仅包含 `.gitkeep` 文件以保持目录结构。
- 暂无实际媒体文件纳入版本控制。
- 如需转为本地资源库，建议启用 **Git LFS** 管理二进制大文件。

## 何时添加本地资源

当出现以下情况时，可以考虑将资源放入本目录：

1. 需要离线可访问的核心示意图或乐谱片段。
2. 拥有自主版权的原创音频示例。
3. 构建 Web 站点时需要打包的静态资源。

## 添加资源步骤

1. 将文件放入对应子目录（如 `_assets/images/diagrams/`）。
2. 在 Markdown 文档中使用相对路径引用，例如：
   ```markdown
   ![五度圈示意图](../_assets/images/diagrams/circle-of-fifths.png)
   ```
3. 若文件较大，启用 Git LFS：
   ```bash
   git lfs track "_assets/audio-examples/*.mp3"
   git lfs track "_assets/images/**/*.png"
   git lfs track "_assets/scores/**/*.pdf"
   ```
4. 更新本说明与相关文档的引用路径。

---

> 返回 [项目根目录](../README.md)
