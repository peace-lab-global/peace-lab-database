---
title: "计算机音乐编程（Computer Music Programming）"
module: "06-Music-Technology"
category: "technology"
difficulty: "intermediate"
tags: ["computer-music-programming"]
last_updated: "2025-05-09"
---

# 计算机音乐编程（Computer Music Programming）

## 用代码写音乐

计算机音乐编程处在音乐和编程的交叉点上——用代码来生成、处理和控制声音。这个领域的迷人之处在于它打破了"乐器"的传统概念：你的乐器就是算法本身，你的表演就是运行程序。

听起来很极客，但其实计算机音乐的历史比你想象的长。1957年，贝尔实验室的马克斯·马修斯（Max Mathews）用 IBM 704 大型机合成了人类历史上第一段计算机生成的音乐。那台计算机占了一整个房间，算力还不如你手机的零头，但它开启了一个全新的领域。

## 主要编程环境

### Max/MSP

Miller Puckette 在1980年代在 IRCAM（巴黎的一个音乐和声学研究中心）开发了 Max，后来 Cycling '74 公司将其商业化为 Max/MSP。

Max 最大的特点是**可视化编程**——你不写一行行的代码，而是在画布上拖拽"对象"（Object），用虚拟的"连线"把它们连起来。信号从一个对象流到另一个对象，就像管道里的水一样。

Max 分为两个层次：
- **Max**——处理离散事件（MIDI消息、数字、列表等），适合做控制逻辑
- **MSP**——处理连续音频信号（音频合成和处理），名字来自"Max Signal Processing"
- **Jitter**——处理视频和3D图形，用于音视觉联动

Max 在学术界和艺术界用得很多，很多交互装置艺术、新媒体音乐作品都是用 Max 做的。Ableton Live 还内置了 Max for Live，让用户可以用 Max 来扩展 DAW 的功能。

### Pure Data (Pd)

Pd 是 Max 的创始人 Miller Puckette 后来做的开源版本。界面和操作逻辑和 Max 很像，但完全免费且开源。功能上比商业版 Max 少一些（特别是视频方面），但核心的音频合成和处理能力差不多。

Pd 在教育领域和嵌入式系统（如 Raspberry Pi 上做声音装置）中特别受欢迎。

### SuperCollider

如果说 Max/MSP 是可视化编程的代表，SuperCollider 就是文本编程的代表。它是一个功能强大的音频编程语言，用代码来合成和处理声音。

SuperCollider 有两个主要组件：
- **scsynth**——音频服务器，负责实时音频合成
- **sclang**——编程语言，用来控制音频服务器

SuperCollider 特别适合算法作曲（Algorithmic Composition）和即时编码演出（Live Coding）——表演者在观众面前实时写代码来创造音乐。

### Csound

1985年由 Barry Vercoe 开发的老牌计算机音乐语言。语法比较古老，但功能极其强大，拥有上千个信号处理模块（Opcode）。很多学术研究和音乐作品仍然基于 Csound。

### Sonic Pi

Sam Aaron 开发的一款面向教育的音乐编程工具。语法简洁友好（基于 Ruby），适合零编程基础的人入门。它的口号是"通过写代码来学音乐，通过做音乐来学编程"。

### Python 生态

Python 虽然不是专门的音乐编程语言，但凭借丰富的库成了音乐计算领域的重要工具：

- **librosa** — 音频分析和特征提取
- **pydub** — 简单的音频操作
- **music21** — 乐谱分析和计算音乐学
- **FluidSynth / pretty_midi** — MIDI 处理和合成
- **TensorFlow/PyTorch** — 用深度学习做音乐生成

## 核心概念

### 数字信号处理（DSP）

DSP（Digital Signal Processing）是计算机音乐编程的技术基础。几个最基本的概念：

**振荡器（Oscillator）**——生成基本波形（正弦波、锯齿波、方波、三角波、噪音等）的模块。这是合成声音的起点。

**滤波器（Filter）**——改变信号的频率特性。低通滤波器（Low-pass）让低频通过、衰减高频，高通滤波器反过来，带通滤波器只让特定频段通过。

**包络（Envelope）**——控制声音的时间演变。ADSR 包络（Attack-Decay-Sustain-Release）是最常见的：声音从无到有（Attack）、衰减到持续电平（Decay→Sustain）、然后消失（Release）。

**调制（Modulation）**——用一个信号来控制另一个信号的参数。比如用低频振荡器（LFO）调制音高产生颤音，调制振幅产生震音。

### 算法作曲（Algorithmic Composition）

用算法来生成音乐内容——旋律、和声、节奏、结构等。方法有很多：

**随机与概率**——最简单的做法：随机选择音符。加上概率权重（比如主音出现的概率更高）就能产生有调性感的旋律。马尔可夫链（Markov Chain）是这方面的经典工具。

**基于规则**——定义一组音乐规则（如"不允许平行五度""旋律线不超过八度"），让算法在规则约束下生成音乐。

**生成语法（Generative Grammar）**——类似语言学中的生成语法，用递归规则来展开音乐结构。L-系统（L-system）是一个有趣的例子，最初用于模拟植物生长，后来被用于音乐生成。

**进化算法**——模拟自然选择，让一批"音乐个体"竞争、交叉、变异，逐渐"进化"出符合审美标准的作品。

### Live Coding

即时编码（Live Coding）是一种表演形式：音乐家在舞台上实时写代码、修改代码来创造和改变音乐，代码通常投影在大屏幕上让观众看到。这种形式模糊了"作曲"和"表演"的边界——你写的不是一首固定的曲子，而是一个不断演变的过程。

主要的 Live Coding 社区和工具：
- **TOPLAP** — Live Coding 的全球社区
- **Algorave** — 用代码做舞曲的运动
- **Tidal Cycles** — 专为 Live Coding 设计的模式语言
- **Sonic Pi** — 前面提到过，也广泛用于 Live Coding

## AI 与音乐生成

近年来，深度学习在音乐生成领域取得了惊人的进展：

**Google Magenta**——基于 TensorFlow 的音乐 AI 研究项目，开发了 MusicVAE、Music Transformer 等模型。

**OpenAI Jukebox/MuseNet**——能生成带有歌词的完整歌曲（虽然质量还不算完美）。

**Meta AudioCraft/MusicGen**——从文本描述生成音乐片段。

这些工具引发了大量关于创意、版权和音乐本质的讨论——当AI能生成听起来不错的音乐时，"作曲"意味着什么？

---

> 相关文档：[MIDI技术](../06-MIDI-Technology/midi-technology.md) | [音乐信息检索](../07-Music-Information-Retrieval/music-information-retrieval.md) | [电子音乐作曲](../../03-Composition-and-Music-Theory/07-Electronic-Music-Composition/electronic-music-composition.md) | [虚拟乐器](../03-Music-Production-Software/03-Virtual-Instruments/virtual-instruments.md)
