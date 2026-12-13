---
title: "音乐信息检索（Music Information Retrieval, MIR）"
module: "06-Music-Technology"
category: "technology"
difficulty: "intermediate"
tags: ["music-information-retrieval"]
last_updated: "2025-05-09"
---

# 音乐信息检索（Music Information Retrieval, MIR）

## 让计算机"听懂"音乐

你随便哼一段旋律，手机就能告诉你这是什么歌——这就是音乐信息检索（MIR）技术在日常生活中最直观的应用。Shazam、SoundHound、网易云音乐的"听歌识曲"功能背后，都是 MIR 算法在工作。

但 MIR 的野心远不止"识别歌曲"。这个领域真正想解决的问题是：如何让计算机像人一样理解音乐？能分析节奏、识别和弦、判断情绪、推荐歌曲、甚至生成音乐。这是一个跨越音乐学、信号处理、机器学习和计算机科学的交叉学科。

## 核心任务

### 音频指纹（Audio Fingerprinting）

Shazam 就是靠这个技术起家的。算法从一段音频中提取一组简短的"指纹"特征，然后和数据库中的指纹进行匹配。即使在嘈杂的环境中，即使录音质量很差，只要有几秒钟的音频片段就能识别。

核心思路是找到音频频谱中的"峰值点"（Spectral Peaks），把这些峰值点的位置编码成指纹。这些指纹对噪音和失真有很强的鲁棒性。

### 节拍追踪（Beat Tracking）

自动检测音乐的节拍位置和速度（BPM）。DJ 软件用它来自动同步两首歌的节拍，音乐制作软件用它来把自由录音对齐到节拍网格上。

这个任务听起来简单（人类不是很容易就能跟着节拍打拍子吗？），但对计算机来说并不容易。特别是遇到节拍不规则的音乐（如自由节拍的爵士、渐快渐慢的古典音乐），算法的准确率会明显下降。

### 和弦识别（Chord Recognition）

自动识别音乐中的和弦进行。这对音乐分析、自动伴奏生成、教学辅助都很有用。算法通常基于色度特征（Chroma Features）——把音频信号分解成12个半音的能量分布，然后和和弦模板匹配。

### 旋律提取（Melody Extraction）

从复杂的混音中提取出主旋律线。这个任务的难点在于：一段音乐里有鼓、贝斯、吉他、键盘、人声等多个声部同时发声，怎么把主旋律单独"抽"出来？

主要的方法包括基于音高显著性（Pitch Salience）的方法和基于深度学习的源分离（Source Separation）方法。

### 音乐推荐（Music Recommendation）

Spotify 的 Discover Weekly、网易云的每日推荐背后都有 MIR 技术。音乐推荐通常结合两种策略：

**协同过滤（Collaborative Filtering）**——"和你听歌品味相似的人还喜欢这些歌"。不需要分析音乐内容，只看用户行为数据。

**内容基础（Content-based）**——分析音乐本身的声学特征（速度、调性、能量、器乐组合等），推荐特征相似的歌曲。

### 音乐情绪识别（Music Emotion Recognition）

自动判断一段音乐的情绪是"快乐""悲伤""激昂"还是"平静"。这在音乐推荐和自动配乐中有广泛应用。

常用的情绪模型是 Russell 的二维情感空间（Valence-Arousal Model）：一个维度是效价（正面/负面），另一个维度是唤醒度（高能量/低能量）。快节奏的大调音乐通常被标注为"快乐"（正效价、高唤醒），慢速的小调音乐则被标注为"悲伤"（负效价、低唤醒）。

## 关键技术

### 音频特征提取

MIR 算法的第一步通常是把原始音频转换成更有意义的特征表示：

**频谱图（Spectrogram）**——把音频的时间-频率-能量分布可视化。短时傅里叶变换（STFT）是最基本的工具。

**梅尔频率倒谱系数（MFCC）**——模仿人耳感知频率的方式来提取特征。在语音识别和音乐分析中广泛使用。

**色度特征（Chroma）**——把所有八度的同名音折叠到一个八度内，得到12个半音的能量分布。对和弦分析和调性分析特别有用。

### 深度学习的冲击

2012年以后，深度学习对 MIR 领域产生了巨大冲击。卷积神经网络（CNN）在音乐分类、标签预测等任务上大幅超越了传统方法。递归神经网络（RNN）和 Transformer 则在序列相关的任务（如和弦识别、节拍追踪）中表现出色。

最近几年，大规模预训练音频模型（如 CLAP、Jukebox、MusicLM）更是把 MIR 的能力推到了新的高度——从音乐生成到文本-音乐检索，很多以前不可能的任务现在都变得可行了。

## 实用工具和库

- **librosa**（Python）——最流行的音频分析库，提供各种特征提取和可视化功能
- **Essentia**（C++/Python）——Music Technology Group 开发的综合性音频分析工具
- **madmom**（Python）——专注于节拍和节奏分析
- **Sonic Visualiser**——可视化音频分析工具，可以加载各种 Vamp 插件

---

> 相关文档：[计算机音乐编程](../08-Computer-Music-Programming/computer-music-programming.md) | [录音技术](../01-Recording-Technology/recording-technology.md) | [音乐心理学](../../04-Musicology/07-Music-Psychology/music-psychology.md)
