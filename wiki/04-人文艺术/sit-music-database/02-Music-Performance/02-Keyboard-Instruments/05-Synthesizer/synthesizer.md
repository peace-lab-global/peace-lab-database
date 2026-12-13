---
title: "合成器"
module: "02-Music-Performance"
category: "instrument"
difficulty: "intermediate"
tags: [合成器, 音色设计, 模块合成, 减法合成, 调制]
last_updated: "2026-04-08"
---

# 合成器（Synthesizer）

> 合成器不模仿任何乐器 —— 它创造全新的声音。

## 概述

合成器（Synthesizer, 简称 Synth）是通过电子方式生成声音的乐器。与电子键盘不同，合成器的核心价值不在于"模拟真实乐器"，而在于**创造原创音色**。从 1960 年代的巨型模块合成器到今天的软件插件，合成器深刻改变了音乐的面貌。

## 合成方式

| 方式 | 原理 | 特点 |
|------|------|------|
| 减法合成（Subtractive） | 从丰富波形中滤除频率 | 最经典，适合温暖的模拟音色 |
| 加法合成（Additive） | 叠加正弦波构建音色 | 精确但复杂 |
| FM 合成（Frequency Modulation） | 频率调制产生泛音 | 金属感、电子钢琴音色 |
| 波表合成（Wavetable） | 在波形表中扫描切换 | 丰富的动态变化 |
| 粒子合成（Granular） | 将声音切成微小颗粒重组 | 实验性、氛围音色 |
| 采样合成（Sample-based） | 基于录音采样回放 | 最接近真实乐器 |

## 基本信号流程

振荡器（OSC）→ 滤波器（Filter）→ 放大器（AMP）→ 效果器（FX）→ 输出

每个环节都有对应的包络线（Envelope, ADSR）和 LFO 来控制时间变化。

## 代表机型

| 合成器 | 年代 | 类型 | 经典音色 |
|--------|------|------|---------|
| Moog Minimoog | 1970 | 模拟单音 | 肥厚的 Bass |
| Roland Juno-106 | 1984 | 模拟复音 | Pad、弦乐垫 |
| Yamaha DX7 | 1983 | FM 合成 | 电子钢琴、铃声 |
| Roland TB-303 | 1981 | 模拟单音 | Acid Bass |
| Korg MS-20 | 1978 | 半模块 | 刺耳的 Lead |

> 相关文档：[电子音乐作曲](../../../03-Composition-and-Music-Theory/07-Electronic-Music-Composition/electronic-music-composition.md) | [虚拟乐器](../../../06-Music-Technology/03-Music-Production-Software/03-Virtual-Instruments/virtual-instruments.md) | [MIDI技术](../../../06-Music-Technology/06-MIDI-Technology/midi-technology.md)
