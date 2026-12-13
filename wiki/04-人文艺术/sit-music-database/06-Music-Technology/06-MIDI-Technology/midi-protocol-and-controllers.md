---
title: "MIDI协议与控制器"
module: "06-Music-Technology"
category: "technology"
difficulty: "intermediate"
tags: [MIDI, MIDI 2.0, 控制器, 协议, 硬件]
last_updated: "2026-07-19"
related:
  - "../03-Music-Production-Software/daw-overview.md"
  - "../08-Computer-Music-Programming/computer-music-programming.md"
prerequisites:
  - "./midi-technology.md"
---

# MIDI协议与控制器

## 概述

MIDI（Musical Instrument Digital Interface，乐器数字接口）是1983年由Dave Smith和Ikutaro Kakehashi（梯郁太郎）共同制定的电子乐器通信标准，它定义了电子乐器、计算机和其他设备之间交换演奏数据的协议。MIDI不传输音频信号，而是传输演奏信息（如音符、力度、控制器变化），使不同制造商的设备能够互相"对话"。四十余年来，MIDI已成为音乐制作、现场表演和多媒体控制的基础设施。2020年发布的MIDI 2.0标准在保持向后兼容的同时，将分辨率从7位提升至32位，引入了每音符控制器（Per-note Controllers）和属性交换（Property Exchange）等革命性特性。

本文系统阐述MIDI 1.0协议的完整技术细节、MIDI 2.0的新特性与架构、硬件控制器的分类与选型、MPE（MIDI Polyphonic Expression）多维表达技术、CV/Gate与MIDI的关系、各种物理传输方式（DIN、USB、BLE），以及OSC（Open Sound Control）协议的对比。

## 核心概念

### MIDI 1.0的历史与意义

**诞生背景**：
- 1981年，Sequential Circuits的Dave Smith在AES（Audio Engineering Society）会议上提出通用合成器接口提案。
- 1982年，Dave Smith与Roland的Ikutaro Kakehashi合作，联合Yamaha、Korg、Kawai等日本制造商制定标准。
- 1983年，MIDI 1.0规范正式发布。第一对MIDI连接：Sequential Circuits Prophet-600 → Roland JP-6。
- 1983年，MIDI标准被MMA（MIDI Manufacturers Association）和AMEI（Association of Musical Electronics Industry，日本）共同维护。

**历史意义**：
- 打破了制造商之间的壁垒，任何品牌的MIDI设备都可以互联。
- 使"一人乐队"成为可能：一个人可以通过MIDI控制多台合成器和鼓机。
- 催生了MIDI音序器（Sequencer）和早期DAW的发展。
- 至今仍是现场表演、录音室和多媒体控制的基础协议。
- 2013年，Dave Smith和Ikutaro Kakehashi因MIDI的贡献获得格莱美技术奖（Technical Grammy Award）。

### MIDI协议基本架构

**消息类型**：
- **通道消息（Channel Messages）**：针对特定MIDI通道（1-16）的消息。
- **系统消息（System Messages）**：不针对特定通道，包括系统实时（System Realtime）、系统通用（System Common）和系统独占（System Exclusive/SysEx）。

**物理层（MIDI 1.0 DIN）**：
- 5针DIN连接器（实际使用3针：Pin 2=地线，Pin 4=电流源，Pin 5=数据线）。
- 电流环路（Current Loop）接口，31.25 kbaud（±1%）异步串行通信。
- 光电耦合器（Optocoupler）隔离，防止接地环路。
- 单向传输：MIDI OUT → MIDI IN。MIDI THRU复制IN的信号（无延迟）。
- 每条MIDI链路最多16个通道。

## 详细讲解

### MIDI 1.0消息详解

**通道语音消息（Channel Voice Messages）**：

| 消息类型 | 状态字节 | 数据字节 | 说明 |
|----------|----------|----------|------|
| Note Off | 0x8n | Note, Velocity | 音符释放 |
| Note On | 0x9n | Note, Velocity | 音符触发（Velocity=0等同Note Off） |
| Polyphonic Aftertouch | 0xAn | Note, Pressure | 每音符触后 |
| Control Change (CC) | 0xBn | CC#, Value | 控制器变化 |
| Program Change | 0xCn | Program# | 音色/程序切换 |
| Channel Aftertouch | 0xDn | Pressure | 通道触后（单值） |
| Pitch Bend | 0xEn | LSB, MSB | 弯音（14位分辨率） |

其中n = 通道号（0-15，对应显示为通道1-16）。

**分辨率限制**：
- 标准CC和Velocity：7位（0-127，共128级）。
- Pitch Bend：14位（LSB+MSB，0-16383，中心值8192）。
- 14位CC（NRPN/RPN）：通过CC#6（Data Entry MSB）和CC#38（Data Entry LSB）组合实现14位分辨率。
- 这些限制是MIDI 2.0需要解决的核心问题。

**常用CC编号**：
- CC#1：调制轮（Modulation Wheel）
- CC#7：通道音量（Channel Volume）
- CC#10：声像（Pan）
- CC#11：表情（Expression）
- CC#64：延音踏板（Sustain Pedal/Damper）
- CC#65：滑音开关（Portamento On/Off）
- CC#71-74：滤波器和谐振控制
- CC#91：混响发送（Reverb Send）
- CC#93：合唱发送（Chorus Send）
- CC#120：全部声音关闭（All Sound Off）
- CC#123：全部音符关闭（All Notes Off）

**系统消息**：
- **系统实时（System Realtime）**：时钟（Clock，0xF8，24 PPQN）、开始（Start，0xFA）、继续（Continue，0xFB）、停止（Stop，0xFC）、活动感应（Active Sensing，0xFE）。可在任何消息中间插入，优先级最高。
- **系统通用（System Common）**：MIDI时间码（MTC，SMPTE同步）、Song Position Pointer、Song Select、Tune Request。
- **系统独占（SysEx，System Exclusive）**：以0xF0开始，0xF7结束。制造商自定义数据格式，用于固件更新、参数批量传输、设备配置等。

### MIDI 2.0（2020）

**MIDI 2.0的核心改进**：

1. **32位分辨率（32-bit Resolution）**：
   - 控制器值从7位（128级）提升至32位（4,294,967,296级）。
   - 弯音从14位提升至32位。
   - 力度从7位提升至16位（65,536级）或32位。
   - 消除了MIDI 1.0中可感知的"阶梯效应"（Stepping），特别是慢速音量渐变和滤波器扫频。

2. **每音符控制器（Per-note Controllers）**：
   - 每个音符可独立附加控制器数据（如每音符弯音、每音符表情、每音符音色变化）。
   - 无需MPE的"通道占用"hack，原生支持多维表达。
   - 每音符音高弯曲（Per-note Pitch Bend）：每个音符独立弯音，无需占用额外通道。

3. **属性交换（Property Exchange）**：
   - 设备之间可以查询和交换结构化元数据（JSON格式）。
   - 例如：DAW可以查询合成器当前所有参数，合成器可以报告可用音色列表。
   - 实现设备配置的自动化和双向通信。

4. **向后兼容（Backwards Compatibility）**：
   - MIDI 2.0设备可以自动检测并回退到MIDI 1.0通信。
   - 通过MIDI-CI（Capability Inquiry）协议进行能力协商。
   - 现有MIDI 1.0设备无需更换即可与MIDI 2.0系统共存。

5. **新的传输层**：
   - MIDI 2.0不绑定特定物理层。
   - 支持USB、网络（Ethernet/Wi-Fi）、蓝牙等传输。
   - 协议消息格式独立于传输方式（UMP，Universal MIDI Packet）。

**UMP（Universal MIDI Packet）**：
- MIDI 2.0的消息封装格式。
- 32位、64位、96位或128位数据包。
- 包含MIDI 1.0兼容消息和MIDI 2.0扩展消息。
- 支持多组（Group）和多通道，突破16通道限制（理论上256组×16通道=4096通道）。

### 硬件控制器分类

**键盘控制器（Keyboard Controllers）**：

- **Arturia KeyLab系列**（KeyLab 49/61/88 MkII）：
  - 半配重/全配重键盘，MIDI和USB连接。
  - 集成Analog Lab软件（数千个经典合成器音色）。
  - 旋钮、推子、打击垫、DAW控制。
  - 适合：合成器演奏、DAW控制、全能制作。

- **Novation Launchkey系列**：
  - 与Ableton Live深度集成（Session View控制）。
  - 和弦模式（Chord Mode）、音阶模式（Scale Mode）。
  - 适合：Ableton Live用户、电子音乐制作。

- **Native Instruments Komplete Kontrol系列**：
  - 与NI Komplete音色库深度集成（NKS标准）。
  - 彩色屏幕显示参数，Light Guide键盘灯光反馈。
  - 适合：使用NI音色库的制作人、影视配乐。

- **Roland A-88MKII**：
  - 88键PHA-4标准配重键盘（钢琴手感）。
  - USB-C，MIDI 2.0就绪。
  - 适合：钢琴演奏者、需要真实键盘手感的制作人。

**打击垫控制器（Pad Controllers）**：

- **Akai MPC系列**（MPC One、MPC X、MPC Live II）：
  - 16个MPC打击垫（力度+触后感应）。
  - 独立运行（无需计算机）或作为DAW控制器。
  - 内置采样器、音序器、效果器。
  - 适合：Hip-Hop/Trap节拍制作、现场表演、采样工作流。

- **Ableton Push 3**：
  - 64个力度感应打击垫（8×8网格）。
  - 独立运行模式（内置处理器和存储）。
  - 与Ableton Live无缝集成：Drum Rack、Slicing、Step Sequencer、MIDI编辑。
  - 适合：Ableton Live用户、电子音乐现场表演。

- **Native Instruments Maschine系列**：
  - 16个打击垫 + 8个旋钮 + 彩色屏幕。
  - 与NI软件深度集成。
  - 适合：节拍制作、声音设计、现场表演。

**网格控制器（Grid Controllers）**：

- **Novation Launchpad系列**（Launchpad X、Launchpad Pro MK3）：
  - 8×8 RGB LED网格。
  - Session View触发、音阶模式、灯光反馈。
  - 适合：Ableton Live现场表演、Clip触发、灯光控制。

**推子/DAW控制器（Fader Controllers）**：

- **Mackie Control Universal（MCU）协议兼容设备**：
  - iCON Platform M+、Behringer X-Touch、PreSonus FaderPort。
  - 电动推子（Motorized Fader）、VU表、DAW传输控制。
  - 适合：混音、自动化编写、多轨录音控制。

- **Avid S系列**（S1、S4、S6）：
  - Pro Tools专用控制面。
  - EuCon协议，深度集成Pro Tools和Logic。
  - 适合：专业混音、影视后期。

### DAW集成与控制映射

**MIDI映射（MIDI Mapping）**：
- 将硬件控制器的物理控件（旋钮、推子、按钮）映射到DAW参数。
- Ableton Live：MIDI Map Mode（Ctrl/Cmd+M），直接点击参数并操作硬件控件。
- Logic Pro：Controller Assignments（Cmd+K），支持Learn模式。
- Pro Tools：MIDI Learn + HUI/MCU协议。

**脚本与深度集成（Scripting）**：
- Ableton Live：Python脚本（Remote Scripts），实现控制器的深度集成（如Push的完整功能）。
- Bitwig Studio：JavaScript控制器脚本。
- Reaper：ReaScript（Lua/Python）+ 自定义OSC映射。
- 深度集成 vs 通用MIDI映射：深度集成提供自动参数反馈、屏幕显示、模式切换；通用映射仅实现基本控制。

### CV/Gate vs MIDI（模块合成器）

**CV/Gate（Control Voltage / Gate）**：
- 模拟合成器的原始控制方式（1960-70年代）。
- CV：电压表示音高（通常1V/Octave或Hz/V标准）。
- Gate：电压表示音符开/关（通常+5V或+10V为开）。
- 无量化限制：CV是连续电压，理论上无限分辨率。
- 无标准化：不同制造商的CV标准可能不同（1V/Oct vs Hz/V）。

**CV/Gate vs MIDI对比**：
- 分辨率：CV连续（无限）vs MIDI 1.0离散（7/14位）vs MIDI 2.0（32位）。
- 多声部：CV/Gate通常单声部（每路CV一个音符）vs MIDI 16通道多声部。
- 延迟：CV几乎零延迟 vs MIDI有微小协议延迟。
- 生态：CV/Gate用于Eurorack模块合成器 vs MIDI用于几乎所有电子乐器。

**CV/MIDI转换**：
- MIDI to CV：Expert Sleepers ES-8/ES-9、Doepfer A-190、Intellijel MIDI 1U。
- CV to MIDI：Doepfer A-192、Expert Sleepers FH-2。
- 现代Eurorack模块常同时支持CV/Gate和MIDI/USB。

### MIDI传输方式

**5针DIN（传统MIDI）**：
- 31.25 kbaud，电流环路，光电隔离。
- 单向，每链路16通道。
- 延迟：约1-3ms（取决于消息长度和链路级联）。
- 仍广泛用于硬件合成器、鼓机、效果器。

**USB MIDI**：
- USB 2.0/3.0传输MIDI数据。
- 双向，带宽远超传统MIDI。
- 即插即用（Class Compliant）或需要驱动。
- 现代键盘控制器和音频接口的标准连接方式。
- 支持多端口（Multi-port）：一个USB连接承载多个MIDI端口。

**BLE MIDI（Bluetooth Low Energy MIDI）**：
- 2015年Apple首先支持（iOS/macOS），后扩展至Android和Windows。
- 无线连接，无需线缆。
- 延迟：约3-10ms（比有线MIDI高，但可接受）。
- 适合：移动设备、无线控制器、不便布线的场景。
- 限制：带宽有限，不适合大量SysEx传输；可能有连接稳定性问题。

**网络MIDI（Network MIDI）**：
- RTP-MIDI（Apple）：通过以太网/Wi-Fi传输MIDI，使用RTP协议。
- rtpMIDI（Tobias Erichsen）：Windows上的RTP-MIDI实现。
- 优势：长距离传输、多对多连接、高带宽。
- 适合：多房间录音室、大型现场系统。

### MPE（MIDI Polyphonic Expression）

**概念**：
- MPE是MIDI 1.0框架内的多维表达扩展（2018年正式纳入MIDI标准）。
- 核心思想：每个音符占用一个MIDI通道，实现每音符独立的弯音、压力和CC控制。
- 通道1为"全局通道"（Global Channel），通道2-16为"音符通道"（Note Channels），最多15个同时发声的音符。

**三个维度的表达**：
- **Strike（击打）**：音符触发时的力度（Velocity）→ 控制音量、亮度。
- **Pressure（压力）**：持续按压的压力（Channel Pressure/Aftertouch）→ 控制颤音、音量变化。
- **Slide（滑动）**：左右滑动（Pitch Bend）→ 控制弯音、音色变化。

**MPE控制器**：

- **ROLI Seaboard系列**（Seaboard Block、Seaboard RISE 2）：
  - 硅胶连续键面（Keywave），无传统琴键。
  - 5维触摸（5D Touch）：Strike、Press、Slide（左右）、Glide（前后）、Lift。
  - 适合：表现力演奏、声音设计、电影配乐。

- **Roger Linn LinnStrument**：
  - 等距（Isomorphic）网格布局（类似弦乐器的音程关系）。
  - 每个格子感应3维：力度、压力、X/Y位置。
  - 适合：吉他手/弦乐手转型、微分音（Microtonal）演奏。

- **Haken Audio Continuum**：
  - 连续触摸表面，无离散按键。
  - 三维感应：X（音高）、Y（音色）、Z（力度/压力）。
  - 适合：极端表现力需求、微分音、实验音乐。

- **Expressive E Osmose**：
  - 传统键盘外形 + 增强表达（每键独立压力、左右摇动、触后）。
  - 与Haken Audio合作的声音引擎。
  - 适合：需要传统键盘手感但要求MPE表达的制作人。

**MPE vs MIDI 2.0**：
- MPE是MIDI 1.0的"hack"：通过占用多个通道实现每音符控制，限制了复音数（最多15音）。
- MIDI 2.0原生支持每音符控制器，无需通道占用，复音数不受限制。
- 当前状态：MPE硬件和软件支持已成熟；MIDI 2.0硬件仍在逐步推出中。

### OSC协议对比（Open Sound Control）

**OSC概述**：
- 由UC Berkeley的CNMAT（Center for New Music and Audio Technologies）于2002年提出。
- 基于UDP/TCP网络协议，使用地址模式（Address Pattern）和类型标签（Type Tag）。
- 数据格式：32位浮点、64位双精度、字符串、Blob等，无7位/14位限制。
- 无固定消息集：用户自定义地址和参数（如 /synth/filter/cutoff 0.75）。

**OSC vs MIDI对比**：

| 特性 | MIDI 1.0 | MIDI 2.0 | OSC |
|------|----------|----------|-----|
| 分辨率 | 7/14位 | 32位 | 32/64位浮点 |
| 消息结构 | 固定消息集 | 扩展消息集 | 自定义地址 |
| 传输层 | DIN/USB/BLE | USB/网络 | UDP/TCP网络 |
| 标准化 | 高（MMA） | 高（MMA） | 低（开放格式） |
| 设备兼容 | 极广 | 逐步扩展 | 需自定义映射 |
| 延迟 | 1-3ms | <1ms | 取决于网络 |
| 适用场景 | 乐器控制 | 乐器控制 | 多媒体、交互装置 |

**OSC应用场景**：
- TouchOSC / Open Stage Control：手机/平板作为自定义控制面。
- Max/MSP、Pure Data、SuperCollider：计算机音乐编程的标准通信协议。
- 多媒体交互装置：传感器数据 → OSC → 音频/视觉处理。
- 灯光控制：部分灯光软件支持OSC输入。
- 注意：OSC不是MIDI的替代品，两者互补。MIDI用于标准化乐器控制，OSC用于自定义和高分辨率数据。

### 实践应用

### 现场表演MIDI系统搭建

**电子音乐现场表演配置**：
1. 主控：Ableton Live（笔记本）+ Push 3（打击垫/键盘）。
2. 硬件合成器：通过MIDI接口（如iConnectivity mioXM）连接2-3台硬件合成器。
3. 效果器：MIDI控制外部效果器参数（如Strymon踏板通过MIDI切换预设）。
4. 同步：Ableton Live发送MIDI Clock同步所有硬件设备的节奏。
5. 灯光：通过MIDI to DMX接口（如Enttec ODE）控制舞台灯光。
6. 备份：所有MIDI连接使用DIN线缆（比USB更可靠），关键路径有冗余。

**乐队现场MIDI配置**：
1. 键盘手：Nord Stage → MIDI OUT → 接口 → 笔记本（MainStage/Logic）。
2. 吉他手：MIDI脚踏控制器（如Morningstar MC8）→ 切换效果器预设和Amp通道。
3. 鼓手：电子鼓（Roland TD-50）→ MIDI → 触发采样和Click Track。
4. 所有设备通过MIDI接口（如MOTU MIDI Express XT）集中管理。
5. 使用MIDI Program Change在歌曲间切换所有设备的预设。

### 录音室MIDI编曲工作流

1. **MIDI键盘输入**：通过88键控制器（如Roland A-88MKII）实时演奏MIDI音符。
2. **量化（Quantization）**：将演奏的MIDI音符对齐到网格（Grid），保留适度的人性化（Humanize）。
3. **MIDI编辑**：在Piano Roll中调整音符时值、力度、位置。
4. **控制器自动化**：录制CC#1（调制轮）、CC#11（表情）的实时变化，增加演奏表现力。
5. **Expression Maps（Cubase）/ Articulation Sets（Logic）**：通过键切换（Keyswitch）触发不同演奏法（Legato、Staccato、Pizzicato等）。
6. **MIDI效果器**：使用琶音器（Arpeggiator）、和弦触发器（Chord Trigger）、随机化器（Randomizer）辅助创作。
7. **导出**：将MIDI数据导出为Standard MIDI File（SMF，.mid）用于交换，或渲染为音频。

### MIDI故障排除

**常见问题与解决**：
- **MIDI设备无响应**：检查MIDI IN/OUT/THRU连接方向（OUT→IN）；确认通道匹配；检查USB驱动。
- **MIDI延迟（Latency）**：减少缓冲区大小（Buffer Size）；使用Thunderbolt/PCIe接口替代USB；减少MIDI链路级联。
- **MIDI反馈环路（MIDI Loop）**：MIDI THRU或软件路由导致消息循环。断开不必要的THRU连接，检查DAW的MIDI路由设置。
- **时钟不同步**：确保只有一个设备发送MIDI Clock（Master），其他设备设为Slave。检查PPQN设置（通常24 PPQN）。
- **Note Off丢失（"卡音"）**：使用CC#123（All Notes Off）或CC#120（All Sound Off）紧急停止。检查MIDI线缆质量。

## 常见问题

**Q1：MIDI 2.0是否意味着我需要更换所有设备？**

A：不需要。MIDI 2.0设计为完全向后兼容MIDI 1.0。MIDI 2.0设备通过MIDI-CI（Capability Inquiry）自动检测对方能力，如果对方仅支持MIDI 1.0，则自动回退到MIDI 1.0通信。现有的MIDI 1.0设备（合成器、控制器、接口）可以继续正常使用。MIDI 2.0的优势需要两端设备都支持才能体现。

**Q2：MPE和MIDI 2.0有什么区别？我应该投资哪个？**

A：MPE是MIDI 1.0框架内的表达扩展，已经成熟，有大量硬件（ROLI、Linnstrument）和软件支持。MIDI 2.0是协议的全面升级，原生支持每音符控制且不受15音限制，但硬件生态仍在建设中。当前建议：如果需要多维表达，MPE硬件已经可用且成熟；如果等待更完善的解决方案，MIDI 2.0硬件将在未来2-3年逐步普及。两者不冲突——MIDI 2.0设备可以运行MPE数据。

**Q3：USB MIDI和传统5针DIN MIDI有音质区别吗？**

A：没有"音质"区别，因为MIDI传输的是数字控制数据（音符、控制器值），不是音频信号。区别在于：(1) 带宽：USB远高于DIN，适合大量SysEx传输；(2) 延迟：USB通常更低（<1ms vs 1-3ms）；(3) 便利性：USB即插即用，无需额外接口；(4) 可靠性：DIN电流环路在长距离和恶劣环境中更稳定。对于演奏实时性要求极高的场景（如现场），两者延迟差异通常不可感知。

**Q4：我需要多少个MIDI通道？**

A：MIDI 1.0每链路16个通道。对于大多数制作场景，16通道足够（16个不同乐器/音色）。如果需要更多：(1) 使用多个MIDI端口（多端口接口如MOTU MIDI Express XT提供多个IN/OUT）；(2) 使用MIDI 2.0的多组（Group）功能（理论4096通道）；(3) 在DAW中使用多个MIDI轨道，每个轨道可独立设置通道。MPE会占用多个通道（每音符一个），此时16通道限制较明显。

**Q5：OSC会取代MIDI吗？**

A：短期内不会。MIDI的优势在于标准化和普遍兼容性——几乎所有电子乐器和音乐软件都支持MIDI。OSC的优势在于灵活性和高分辨率，但缺乏标准化消息集，需要自定义映射。两者互补：MIDI用于标准乐器控制和设备互联，OSC用于自定义控制、多媒体交互和高分辨率数据。MIDI 2.0的32位分辨率和属性交换功能进一步缩小了与OSC的差距。

## 参考文献

1. MIDI Manufacturers Association. (2020). *MIDI 2.0 Specification*. MMA.
2. MIDI Manufacturers Association. (1996). *MIDI 1.0 Detailed Specification* (Version 4.2). MMA.
3. Manning, P. (2013). *Electronic and Computer Music* (4th ed.). Oxford University Press.
4. Wright, M. (2005). *Open Sound Control: An Enabling Technology for Musical Networking*. Organised Sound, 10(3).
5. ROLI Ltd. (2023). *MPE (MIDI Polyphonic Expression) Specification*. ROLI.
6. Collins, N. (2010). *Handmade Electronic Music: The Art of Hardware Hacking* (2nd ed.). Routledge.
7. USB Implementers Forum. (2023). *USB Device Class Definition for MIDI Devices* (Version 2.0). USB-IF.
8. Kakehashi, I. (2002). *I Believed in the Future: An Autobiography*. MIT Press.

## 交叉引用

→ [MIDI技术基础](./midi-technology.md)
→ [DAW概述](../03-Music-Production-Software/daw-overview.md)
→ [计算机音乐编程](../08-Computer-Music-Programming/computer-music-programming.md)
→ [DAW对比指南](../03-Music-Production-Software/daw-comparison-guide.md)
→ [音频设备指南](../05-Audio-Equipment/audio-equipment-guide.md)
