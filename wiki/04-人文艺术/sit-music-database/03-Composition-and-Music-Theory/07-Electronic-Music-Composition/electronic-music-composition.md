---
title: "电子音乐作曲 (Electronic Music Composition)"
module: "03-Composition-and-Music-Theory"
category: "theory"
difficulty: "intermediate"
tags: ["electronic-music-composition"]
last_updated: "2025-05-09"
---

# 电子音乐作曲 (Electronic Music Composition)

## 什么是电子音乐作曲

电子音乐作曲（Electronic Music Composition）指的是用电子手段——合成器、采样器、计算机、数字音频工作站等——来创作音乐。跟传统作曲最大的区别在于：你不是在纸上写音符让别人去演奏，而是直接在机器上"制造"声音。

这个领域的边界其实很模糊。学院派会用Max/MSP写算法生成音乐，流行音乐制作人在Ableton里编beat也算电子音乐创作，地下俱乐部的DJ用模块合成器做实验噪音也是。从勋伯格时代的电子实验到今天的卧室制作人，电子音乐作曲这个"筐"里装着太多不同的东西。

不过有一点是共通的：电子音乐让你能直接控制声音本身——不只是音高和节奏，还包括音色的每一个细节。这是传统乐器做不到的。

## 电子音乐的历史脉络

### 早期实验 (1920s-1940s)

电子音乐的故事要从几件"怪乐器"说起。

- **特雷门琴（Theremin, 1920）**：由俄国物理学家列夫·特雷门发明。不用碰就能演奏——两根天线感应手的位置来控制音高和音量。听起来像科幻电影里的声音，因为它确实被大量用在了科幻电影配乐里
- **马特诺电子琴（Ondes Martenot, 1928）**：法国人马特诺发明，梅西安（Olivier Messiaen）非常喜欢用它，在《图伦加利拉交响曲》里给了它重要角色

### 具象音乐与电子音乐工作室 (1940s-1950s)

二战后，两个重要的流派几乎同时出现：

**具象音乐（Musique Concrète，法语）**：由皮埃尔·舍费尔（Pierre Schaeffer）在巴黎创立。核心理念是录下真实世界的声音（火车声、关门声、说话声），然后通过剪切、倒放、变速、叠加等手法把它们变成音乐材料。这个思路影响了后来的采样技术和嘻哈音乐中的采样文化。

**电子音乐（Elektronische Musik，德语）**：以科隆的西德广播电子音乐工作室（WDR Studio）为中心，施托克豪森（Karlheinz Stockhausen）是核心人物。他们拒绝使用现实中录下的声音，坚持用纯粹的电子信号——正弦波、方波、锯齿波——从零开始"合成"所有声音。

这两条路线后来逐渐融合了——今天的电子音乐制作人既用合成器也用采样，没人再纠结这个区别了。

### 合成器时代 (1960s-1980s)

- **穆格合成器（Moog Synthesizer, 1964）**：罗伯特·穆格（Robert Moog）发明的模拟合成器，让电子音色走出了实验室。温迪·卡洛斯（Wendy Carlos）1968年用穆格合成器演奏巴赫的专辑《Switched-On Bach》直接让合成器在流行文化中火了起来
- **FM合成（FM Synthesis, 1970s）**：约翰·乔宁（John Chowning）在斯坦福大学发明，后来被雅马哈用在了DX7合成器上。那个标志性的"电子钢琴"音色，80年代的流行歌几乎每首都有
- **MIDI标准（1983）**：乐器数字接口（Musical Instrument Digital Interface）的出现让不同品牌的电子乐器可以互相通信，这是电子音乐发展史上最重要的技术标准之一

### 数字时代 (1990s-至今)

计算机的普及彻底改变了游戏规则。DAW（Digital Audio Workstation，数字音频工作站）让任何人都可以在一台笔记本电脑上完成从创作到混音的全部流程。软件合成器（Software Synthesizer / VST）替代了大量昂贵的硬件设备。

## 声音合成基础

### 减法合成 (Subtractive Synthesis)

最经典也最直觉的合成方式。基本思路：先用振荡器（Oscillator）产生一个含有丰富泛音的原始波形（锯齿波、方波等），然后用滤波器（Filter）"减掉"不需要的频率成分。

就像雕塑——先有一块完整的大理石，然后凿掉多余的部分，剩下的就是你要的形状。

**关键组件：**
- **振荡器（OSC）**：产生基础波形。常见波形包括锯齿波（Sawtooth，泛音丰富）、方波（Square，空心感）、三角波（Triangle，柔和）、正弦波（Sine，最纯净）
- **滤波器（Filter）**：塑造音色。低通滤波器（Low-Pass Filter, LPF）只让低频通过；高通滤波器（HPF）只让高频通过；带通滤波器（BPF）只留中间一段
- **放大器/包络（Amplifier/Envelope, ADSR）**：控制声音的"生命周期"——起音（Attack）、衰减（Decay）、持续（Sustain）、释放（Release）。钢琴的声音是快起音+长衰减，风琴是快起音+持续+快释放
- **LFO（Low Frequency Oscillator）**：低频振荡器，不发声但可以周期性地调制其他参数，产生颤音、哇音等效果

### 加法合成 (Additive Synthesis)

跟减法相反：从零开始，一个一个地叠加正弦波泛音来构建音色。理论上任何声音都可以用足够多的正弦波叠加出来（傅里叶定理）。

这个方法在理论上很完美，实际操作起来很累——你得控制几十上百个正弦波的频率、振幅和包络。所以实际使用不如减法合成普及。

### FM合成 (Frequency Modulation Synthesis)

一个振荡器的输出去调制另一个振荡器的频率。听起来很数学，结果却很有趣——少量的振荡器就能产生极其复杂的泛音结构，特别擅长做金属质感、钟声、电钢琴等音色。

雅马哈DX7（1983年推出）是FM合成最成功的商业化产品。它的音色几乎定义了80年代流行音乐的声音。

### 粒子合成 (Granular Synthesis)

把声音切成极小的"颗粒"（通常 10-50 毫秒），然后把这些颗粒重新组合、叠加、拉伸。就像把一张照片打碎成无数小碎片，然后用碎片拼出新的图案。

粒子合成特别适合做"时间拉伸"——把一秒钟的声音拉长到一分钟而不改变音高，或者反过来。这在电影配乐和实验音乐中用得很多。

### 采样 (Sampling)

录下一段真实的声音，然后用键盘或打击垫来触发它。你可以改变它的音高、速度、起点、循环方式等等。

采样是电子音乐制作中最常用的手段之一。从交响乐的虚拟乐器（Sample Library）到嘻哈音乐里对老唱片的"挖宝"（Digging/Crate Digging），都是采样的应用。

## 电子音乐的创作流程

### 基于DAW的创作

现代电子音乐创作大多在DAW中完成。常见的DAW包括：
- **Ableton Live**：现场演出和电子音乐制作的首选
- **Logic Pro**：苹果生态内的全能DAW
- **FL Studio**：以直觉化的操作界面闻名
- **Cubase/Nuendo**：专业音频制作的老牌选择
- **Reaper**：轻量级但功能强大，性价比极高

### 创作方法

电子音乐的创作方法跟传统作曲很不一样：

**1. 线性创作（Linear）**：像写文章一样从头写到尾，一个段落接一个段落。适合有明确结构规划的作品。

**2. 循环/Session式创作**：先做一堆循环（Loop）和片段，然后把它们拼接、叠加、编排成完整作品。Ableton Live的Session View就是为这种工作方式设计的。

**3. 即兴录制**：接上合成器或者MIDI控制器，开录，边弹边找感觉。好的段落留下来，不好的删掉。很多电子音乐人的创作其实就是"录了删、删了录"的过程。

**4. 算法/生成式（Algorithmic/Generative）**：用编程的方式让计算机按照一定规则自动生成音乐。Max/MSP、SuperCollider、Pure Data是常用的工具。这种方法在学院派电子音乐中很流行。

## 电子音乐的主要流派

### 氛围音乐 (Ambient)

布莱恩·伊诺（Brian Eno）在1978年定义了这个流派：音乐应该像环境光一样存在——"可以被注意也可以被忽略"。特点是缓慢变化的音色、没有明显的节拍、营造空间感和氛围。

### Techno

起源于1980年代的底特律。以 4/4 拍底鼓驱动、重复的合成器音型、机械感强烈。灵魂人物：胡安·阿特金斯（Juan Atkins）、德里克·梅（Derrick May）、凯文·桑德森（Kevin Saunderson）。

### House

起源于1980年代的芝加哥。比Techno更"温暖"，常用采样的人声、灵魂乐元素。弗兰基·纳克尔斯（Frankie Knuckles）被称为"House音乐之父"。

### IDM (Intelligent Dance Music)

名字有点争议，但泛指那些"不一定能跳舞但很有意思"的电子音乐。代表人物：Aphex Twin、Autechre、Boards of Canada。

## 推荐学习资源

### 入门书籍

- 《声音合成与采样》（Martin Russ：*Sound Synthesis and Sampling*）
- 《电子音乐与声音设计》（Alessandro Cipriani & Maurizio Giri：*Electronic Music and Sound Design*）
- 《计算机音乐教程》（Curtis Roads：*The Computer Music Tutorial*）——篇幅巨大但极其全面

### 在线资源

- **Syntorial**：交互式合成器教学软件
- **Learning Synths by Ableton**：Ableton官方的合成器入门网站，免费且做得很好
- **Sonic Pi**：用编程做音乐的入门工具，免费开源

---

> **延伸阅读**
> - [现代作曲技法](../06-Modern-Composition-Techniques/modern-techniques.md)
> - [影视配乐](../08-Film-Scoring/film-scoring.md)
> - [录音技术](../../06-Music-Technology/01-Recording-Technology/recording-technology.md)
