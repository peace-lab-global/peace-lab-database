---
title: "虚拟乐器（Virtual Instruments）"
module: "06-Music-Technology"
category: "technology"
difficulty: "intermediate"
tags: ["virtual-instruments"]
last_updated: "2025-05-09"
---

# 虚拟乐器（Virtual Instruments）

## 软件里的"乐手"

虚拟乐器（Virtual Instruments, VSTi/AU）本质上就是用软件模拟真实乐器或创造全新声音的工具。二十年前，想在编曲中用到管弦乐队的声音，要么花大价钱请真人演奏，要么忍受MIDI音源那种塑料感十足的声音。现在，一套高质量的采样库能提供几乎以假乱真的管弦乐音色，而软件合成器则能创造出真实乐器根本发不出的声音。

## 两大类型

### 采样器（Sampler）

采样器的原理直白得不能再直白：把真实乐器的声音录下来（采样），存在硬盘里，弹MIDI键盘的时候回放对应的录音。

但魔鬼在细节里。一个专业的钢琴采样库可能包含每个琴键在十几种不同力度下的录音，加上延音踏板的各种组合，再加上不同话筒位置的录音版本——总共可能几十GB的数据。这还只是一架钢琴。

**Native Instruments Kontakt** 是目前最通用的采样器平台，市面上大量的第三方采样库都基于 Kontakt 运行。它的脚本引擎允许开发者做非常复杂的演奏逻辑——比如弦乐的弓法切换、管乐的气息控制等。

其他主流采样器包括：
- **Steinberg HALion** — Cubase 的原生采样器
- **Apple EXS24 / Sampler** — Logic Pro 内置
- **Decent Sampler** — 免费开源的轻量级采样器

### 合成器（Synthesizer）

合成器不依赖预录的声音，而是从基本的波形出发，通过各种加工手段"合成"出声音。就像画画不是拍照——合成器是从点线面开始"画"出声音，而不是"拍"下来真实的声音。

主要的合成方式：

**减法合成（Subtractive Synthesis）**——从一个谐波丰富的波形（如锯齿波）出发，用滤波器（Filter）"减去"不需要的频率。这是最经典也最直觉的合成方式，Moog 和 Roland 的经典模拟合成器都是这个原理。

**加法合成（Additive Synthesis）**——反过来，从最简单的正弦波开始，叠加不同频率和振幅的正弦波来构建复杂的音色。理论上可以合成任何声音，但参数太多，操控起来比较复杂。

**频率调制合成（FM Synthesis）**——用一个振荡器的频率去调制另一个振荡器。Yamaha DX7 就是用这种方式制造出了1980年代最标志性的电钢琴和铃声音色。FM 合成的特点是能产生非常丰富的金属质感和钟声质感。

**波表合成（Wavetable Synthesis）**——在波形表（一系列逐渐变化的波形）之间平滑过渡，产生不断演变的音色。Xfer Records 的 Serum 是这个领域的王者，凭借直观的界面和强大的功能成了电子音乐制作人的标配。

**物理建模合成（Physical Modeling）**——用数学模型模拟真实乐器的物理特性（弦的振动、管的共鸣等）。Modartt 的 Pianoteq 用这种方式模拟钢琴，安装包只有几十MB（采样钢琴动辄几十GB），而且对触键的响应比采样更自然。

**粒子合成（Granular Synthesis）**——把音频切成微小的"粒子"（通常只有几十毫秒），然后用各种方式重新组合和播放这些粒子。效果从空灵的氛围垫到破碎的声音纹理都有可能。

## 主流虚拟乐器推荐

### 管弦乐
- **Spitfire Audio** — BBC Symphony Orchestra（有免费版）、各种特色乐库
- **EastWest** — Hollywood Orchestra 系列，好莱坞录音棚采样
- **Orchestral Tools** — Berlin 系列，柏林音乐厅采样
- **Vienna Symphonic Library** — 最全面的管弦乐采样系统

### 钢琴
- **Modartt Pianoteq** — 物理建模，体积小，手感自然
- **Native Instruments Piano** — 基于 Kontakt 的采样钢琴
- **Spectrasonics Keyscape** — 涵盖各种键盘乐器

### 合成器
- **Xfer Serum** — 波表合成的标杆
- **u-he Diva** — 模拟合成器模拟的天花板
- **Native Instruments Massive X** — 复杂音色设计
- **Vital** — 免费开源的波表合成器，品质惊人

### 吉他和贝斯
- **Ample Sound** — 品质不错的吉他和贝斯采样
- **IK Multimedia MODO Bass** — 物理建模贝斯

## 使用技巧

**力度层（Velocity Layer）**——好的虚拟乐器会根据你弹键盘的力度切换不同的采样。编曲时注意调整 MIDI 音符的力度值，不要所有音符都是同一个力度，否则听起来像机器人在演奏。

**表情控制（Expression）**——用 MIDI CC（如 CC1 调制轮、CC11 表情）来实时控制音色的变化。弦乐的渐强渐弱、管乐的气息起伏，都需要通过表情控制来实现。

**混合使用**——不同厂商的音色库各有特点。一些制作人会混合使用多个品牌的音色——比如用 Spitfire 的弦乐长音加上 Berlin 的弦乐短弓——来获得更丰富的效果。

---

> 相关文档：[DAW概述](../01-DAW/daw-overview.md) | [MIDI技术](../../06-MIDI-Technology/midi-technology.md) | [音频编辑](../02-Audio-Editing/audio-editing.md) | [电子音乐作曲](../../../03-Composition-and-Music-Theory/07-Electronic-Music-Composition/electronic-music-composition.md)
