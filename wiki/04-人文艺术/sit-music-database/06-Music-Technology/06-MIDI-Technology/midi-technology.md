---
title: "MIDI 技术（MIDI Technology）"
module: "06-Music-Technology"
category: "technology"
difficulty: "intermediate"
tags: ["midi-technology"]
last_updated: "2025-05-09"
---

# MIDI 技术（MIDI Technology）

## 电子乐器的"普通话"

MIDI（Musical Instrument Digital Interface，乐器数字接口）是1983年诞生的一个通信协议。在 MIDI 出现之前，不同品牌的电子乐器之间完全无法"对话"——Roland 的合成器控制不了 Yamaha 的音源，就像一个讲日语的人和一个讲德语的人互相听不懂。

MIDI 解决的就是这个问题。它定义了一套通用的"语言"，让所有支持 MIDI 的设备都能互相通信。而且这套标准已经用了四十多年，虽然经过了扩展和升级，但基本框架一直向后兼容。在音乐技术领域，这种长寿是非常罕见的。

## MIDI 不是声音

这是最重要的一点，也是新手最容易搞混的：**MIDI 传输的不是声音，而是指令**。

打个比方：乐谱不是音乐，乐谱是告诉乐手"什么时候弹什么音、弹多响、弹多长"的指令。MIDI 就是数字版的乐谱。它告诉音源（合成器、采样器等）："现在弹一个 C4 音，力度是 100，持续半拍。"至于这个 C4 听起来是钢琴声还是小提琴声，取决于接收端用什么音色。

这意味着同一段 MIDI 数据可以用不同的音色回放，可以随时修改音高、节奏、力度，文件体积极小（一首歌的 MIDI 文件可能只有几十KB）。

## MIDI 消息类型

### 音符消息（Note Messages）

- **Note On**——"开始弹这个音"。包含三个信息：通道（Channel）、音高（Note Number，0-127，60=中央C）、力度（Velocity，0-127）
- **Note Off**——"松开这个音"。或者发一个力度为0的 Note On，效果一样

### 控制变化（Control Change, CC）

CC 消息用来传输连续变化的控制信号，就像旋钮和推子。常用的 CC 编号：

| CC编号 | 功能 | 说明 |
|--------|------|------|
| CC1 | 调制轮（Modulation） | 通常映射到颤音或其他表情效果 |
| CC7 | 主音量（Main Volume） | 控制通道音量 |
| CC10 | 声像（Pan） | 0=最左，64=中央，127=最右 |
| CC11 | 表情（Expression） | 在 CC7 的基础上做动态变化 |
| CC64 | 延音踏板（Sustain） | 0-63=关，64-127=开 |
| CC74 | 滤波器截止频率 | 合成器中常用 |

一共有128个CC编号可用，不同的设备和软件可以自由分配功能。

### 弯音（Pitch Bend）

专门用来做滑音效果的消息。它的精度比普通 CC 高得多——14位分辨率（0-16383），可以做非常平滑的音高滑动。

### 程序变换（Program Change）

用来切换音色/预设。发一个 Program Change 消息就能让音源切换到另一个音色。

### 触后（Aftertouch）

按下键盘后继续加压产生的信号。分为通道触后（Channel Aftertouch，整个键盘共用一个值）和复音触后（Polyphonic Aftertouch，每个键独立的值）。高端键盘才支持复音触后。

## MIDI 通道

MIDI 一共有16个通道（Channel），相当于16条平行的轨道。一根 MIDI 线里可以同时传输16个不同乐器的数据，每个乐器占一个通道。通道10传统上保留给打击乐器。

## MIDI 硬件

### MIDI 接口

传统的 MIDI 接口是5针DIN接口（那个圆形的接口），分为 MIDI IN（输入）、MIDI OUT（输出）和 MIDI THRU（直通，把收到的信号原封不动转发出去）。

现在越来越多的设备直接通过 USB 传输 MIDI 数据，省去了传统 MIDI 线。但传统 DIN 接口仍然广泛存在于硬件合成器和音源模块上。

### MIDI 控制器

MIDI 控制器自己不发声，它只是把你的演奏动作转换成 MIDI 信号发送给电脑或音源。常见类型：

- **键盘控制器**——最常见，从25键的迷你键盘到88键全配重都有
- **打击垫控制器**——如 Akai MPC、Native Instruments Maschine，用橡胶垫触发声音
- **旋钮/推子控制器**——如 Novation Launch Control，用来控制 DAW 中的混音参数
- **风控制器**——如 Akai EWI，模拟管乐器的吹奏方式

## MIDI 2.0

2020年正式发布的 MIDI 2.0 是MIDI标准40年来最大的一次升级。主要改进：

**更高的分辨率**——力度从7位（128级）提升到16位（65,536级），CC 从7位提升到32位。这意味着更细腻的控制，特别是对表情和力度敏感的演奏。

**双向通信**——MIDI 1.0 是单向的（发送端→接收端），MIDI 2.0 支持双向通信。设备可以互相"询问"对方支持什么功能，然后自动配置。

**逐音符表达（Per-note Expression）**——每个音符可以独立控制音高弯曲、力度变化等。这在 MIDI 1.0 中是做不到的（弯音是作用于整个通道的）。

**向后兼容**——MIDI 2.0 设备可以和 MIDI 1.0 设备协作，不会出现兼容性问题。

## MPE（MIDI 多复音表达）

MPE（MIDI Polyphonic Expression）是在 MIDI 2.0 之前就出现的一个扩展规范，用巧妙的方式在 MIDI 1.0 的框架内实现了逐音符的独立表达。核心思路是给每个音符分配一个独立的 MIDI 通道。

MPE 的兴起和新型控制器密切相关——Roger Linn 的 LinnStrument、ROLI Seaboard 等多维控制器需要每个手指独立控制音高、压力和滑动，传统 MIDI 做不到，MPE 解决了这个问题。

---

> 相关文档：[虚拟乐器](../03-Music-Production-Software/03-Virtual-Instruments/virtual-instruments.md) | [DAW概述](../03-Music-Production-Software/01-DAW/daw-overview.md) | [电子键盘](../../02-Music-Performance/02-Keyboard-Instruments/04-Electronic-Keyboard/electronic-keyboard.md) | [计算机音乐编程](../08-Computer-Music-Programming/computer-music-programming.md)
