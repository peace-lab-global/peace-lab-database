---
title: "脑波音乐工程与 DIY 指南（Brainwave Music Engineering & DIY Guide）"
module: "11-Brainwave-Science"
category: "technology"
difficulty: "intermediate"
tags: [脑波音乐制作, 双耳节拍DIY, 等时性音调制作, 声学设计, 工具评测, 安全规范]
related:
  - "../02-Brainwave-Entrainment-Technologies/brainwave-entrainment-technologies.md"
  - "../03-Brainwave-and-Focus-Work/brainwave-focus-work.md"
  - "../../06-Music-Technology/03-Music-Production-Software/01-DAW/daw-overview.md"
last_updated: "2026-05-17"
---

# 脑波音乐工程与 DIY 指南（Brainwave Music Engineering & DIY Guide）

> 从理论到实践——这一章教你如何自己制作脑波音乐，以及如何评判市面上的脑波音乐产品。

---

## 一、脑波音乐的声学设计原则

### 1.1 核心参数矩阵

| 参数 | 专注（Beta） | 放松（Alpha） | 冥想（Theta） | 睡眠（Delta） |
|:---|:---|:---|:---|:---|
| **BPM** | 85–100 | 60–80 | 无节拍或 <60 | 递减至 <40 |
| **双耳节拍 Hz** | 14–18 | 8–12 | 4–7 | 1–3 |
| **载波频率 Hz** | 200–400 | 200–400 | 100–300 | 100–200 |
| **音色** | Lo-Fi/Downtempo | 环境 pad/钢琴 | Drone/颂钵 | 极慢 pad/棕色噪声 |
| **动态范围 dB** | 12–15 | 8–12 | 6–10 | <6 |
| **起振时间 ms** | >100 | >300 | >500 | >1000 |
| **结构** | 循环式 | 渐进简化 | 无明确结构 | 极简递减 |
| **歌词** | 禁止 | 禁止 | 禁止 | 禁止 |
| **总时长 min** | 30–90 | 20–45 | 20–60 | 60–90 |

### 1.2 关键声学指标

**起振时间（Attack Time）**：

| 目标状态 | 最大 Attack | 原因 |
|:---|:---|:---|
| 专注 | >100 ms | 避免触发脑干反射性警觉 |
| 放松/冥想 | >500 ms | 需要极度柔和的声音包络 |
| 睡眠 | >1000 ms | 几乎不可感知的渐入 |

**音量变化率（Loudness Change Rate）**：

| 场景 | 最大变化率 | 原因 |
|:---|:---|:---|
| 专注 | <2 dB/s | 维持稳定注意 |
| 冥想 | <1 dB/s | 避免任何惊跳 |
| 睡眠 | <0.5 dB/s | 不中断入睡过程 |

**频率范围**：

| 用途 | 推荐频率范围 | 避免 |
|:---|:---|:---|
| 专注 | 200–2000 Hz 中频区 | >4 kHz 高频尖峰 |
| 冥想 | 100–1000 Hz | 2–5 kHz 敏感区域 |
| 睡眠 | 50–500 Hz 低频为主 | >1 kHz |

---

## 二、DIY 工具链

### 2.1 双耳节拍生成工具

| 工具 | 平台 | 价格 | 功能 | 适合 |
|:---|:---|:---|:---|:---|
| **Gnaural** | Win/Mac/Linux | 免费 | 开源双耳节拍生成器，可编程频率渐变 | 研究/DIY |
| **myNoise.net** | Web | 免费/捐赠 | 在线声景生成器，内置双耳节拍控制 | 快速体验 |
| **Audacity** | Win/Mac/Linux | 免费 | 开源音频编辑器，可手动生成双耳节拍 | 完全自定义 |
| **Brain.fm** | Web/iOS/Android | 付费 | AI 生成的专注/睡眠音乐 | 直接使用 |
| **Endel** | iOS/Android/Web | 付费 | AI 自适应声景 | 全天候使用 |
| **betterSleep** | iOS/Android | 免费/付费 | 睡眠音乐混合器 | 睡眠 |
| **Brainwave Studio** | iOS/Android | 付费 | 专业双耳节拍生成器 | 高级用户 |

### 2.2 用 Audacity 制作双耳节拍（步骤）

**目标：制作 14 Hz 专注双耳节拍 + 粉红噪声底噪**

1. **生成左声道载波**：`Generate → Tone` → 频率 200 Hz，波形 Sine，时长 30 分钟
2. **生成右声道载波**：`Generate → Tone` → 频率 214 Hz（= 200 + 14）
3. **合并为立体声**：将两个单声道分别放在左右声道
4. **降低音量**：将双耳节拍音量降至 -24 dB（作为底层）
5. **添加载体音乐**：导入一段 Lo-Fi 或环境音乐，音量设为 -6 dB
6. **添加粉红噪声**：`Generate → Noise` → Pink，音量 -30 dB
7. **导出为 WAV/FLAC**（不要压缩为低比特率 MP3，会损失双耳节拍精度）

### 2.3 用 Gnaural 制作渐变方案

Gnaural 使用 XML 格式的"方案文件"，可以编程实现频率渐变：

```
# Alpha-Beta Bridge 方案（10 分钟热身）
# 时间轴: 0-10 min
# 差频: 10 Hz → 14 Hz（线性渐变）
# 载波: 300 Hz
# 总时长: 600 秒
# 节点:
#   0 秒:  差频 10 Hz（Alpha）
#   300 秒: 差频 12 Hz（过渡）
#   600 秒: 差频 14 Hz（Beta）
```

### 2.4 DAW 中嵌入双耳节拍（以 Ableton Live 为例）

1. 新建两条音频轨道
2. 轨道 1（左）：`Operator` 合成器 → Sine 波 → 200 Hz → Pan 100% Left
3. 轨道 2（右）：`Operator` 合成器 → Sine 波 → 214 Hz → Pan 100% Right
4. 轨道 3：载体音乐（Lo-Fi 循环）
5. 轨道 4：粉红噪声（低音量底噪）
6. **关键**：最终输出必须是立体声；不可使用 Mono 合并

---

## 三、商业化产品评测

### 3.1 产品对比

| 产品 | 技术基础 | 定价 | 科学可信度 | 用户体验 | 推荐度 |
|:---|:---|:---|:---|:---|:---|
| **Brain.fm** | AI 生成 + EEG 研究依据 | $7/月 | 中高（有独立研究引用） | 优秀 | ★★★★ |
| **Endel** | AI 自适应声景 | $6/月 | 中（概念合理但缺乏直接验证） | 优秀 | ★★★★ |
| **Focus@Will** | 基于注意力研究的频道 | $8/月 | 中 | 良好 | ★★★ |
| **Calm** | 冥想/睡眠为主 | $15/月 | 低（未声称脑波技术） | 优秀 | ★★★ |
| **Headspace** | 正念/冥想引导 | $13/月 | 低（正念研究丰富但非脑波类） | 优秀 | ★★★ |
| **Hemi-Sync** | Monroe 研究所专利双耳节拍 | $10–30/专辑 | 低中（早期研究多，近期少） | 复古 | ★★ |
| **Holosync** | 多层双耳节拍 | $200+/级别 | 低（声称被夸大） | 缓慢渐进 | ★ |

### 3.2 营销声称 vs 科学现实

| 营销声称 | 科学现实 | 评级 |
|:---|:---|:---|
| "几分钟内改变脑波" | 确实可以在 5–15 分钟内检测到变化 | 基本准确 |
| "提升认知表现" | 小到中等效应（g ≈ 0.28） | 轻度夸大 |
| "替代深度睡眠" | 没有证据 | 虚假 |
| "永久改变大脑" | 无长期结构性改变证据 | 虚假 |
| "适合所有人" | 个体差异巨大 | 虚假 |
| "临床级治疗" | 不等于医疗设备 | 严重夸大 |

---

## 四、安全与伦理规范

### 4.1 安全参数

| 参数 | 安全范围 | 危险阈值 |
|:---|:---|:---|
| **音量** | 50–65 dB | >85 dB（长期听力损伤） |
| **单次使用** | 15–60 分钟 | >90 分钟（疲劳、头痛） |
| **每日总使用** | <3 小时 | >6 小时 |
| **双耳节拍频率** | 1–40 Hz | >40 Hz 无效但不危险 |
| **等时性脉冲频率** | 避开 15–25 Hz（癫痫风险频段） | 15–25 Hz 对癫痫患者危险 |

### 4.2 人群安全指南

| 人群 | 建议 |
|:---|:---|
| **健康成年人** | 可自由使用，注意音量和时长 |
| **ADHD 患者** | 可作为辅助工具，不能替代药物/行为治疗 |
| **焦虑症患者** | Alpha/Theta 音乐可作为辅助，但需专业指导 |
| **癫痫患者** | **避免所有脉冲类刺激**，双耳节拍需医生同意 |
| **孕妇** | 声学夹带无特殊风险，但避免 tACS/tDCS |
| **儿童 (<12)** | 不建议使用双耳节拍/等时性音调 |
| **老年人** | 可安全使用，注意听力下降可能影响双耳节拍效果 |
| **听力障碍** | 双耳节拍需双耳听力；可用等时性音调替代 |

### 4.3 伦理考量

| 问题 | 说明 |
|:---|:---|
| **知情同意** | 使用者应了解脑波夹带的效应是温和的、可逆的、非永久性的 |
| **过度依赖** | 不应鼓励用脑波音乐替代健康的生活习惯（运动、社交、睡眠） |
| **虚假声称** | 不应将脑波音乐包装为"治愈"任何疾病的手段 |
| **数据隐私** | EEG 消费设备收集的脑波数据属于敏感生物信息，需严格保护 |
| **儿童营销** | 不应将脑波夹带产品营销给儿童及其家长 |

---

## 五、前沿：闭环系统与 AI 生成

### 5.1 闭环脑波-音乐系统

| 系统 | 原理 | 进展 | 局限性 |
|:---|:---|:---|---|
| **实时 EEG 反馈** | EEG 检测脑波 → 算法分析 → 调整音乐参数 | 实验室阶段 | 设备笨重、延迟 |
| **心率变异性驱动** | HRV 估算自主神经状态 → 选择音乐 | 商业化（Endel） | 间接推断脑波 |
| **AI 生成音乐** | 深度学习根据目标脑波生成最优声学刺激 | 快速发展 | 音乐质量不稳定 |

### 5.2 未来 5 年的预测

| 方向 | 可行性 | 时间框架 |
|:---|:---|:---|
| 消费级 EEG + 自适应音乐 | 高 | 2–3 年 |
| 个性化"脑波指纹"方案 | 中 | 3–5 年 |
| FDA 批准的脑波音乐治疗设备 | 低 | 5–10 年 |
| 40 Hz Gamma 听觉刺激的临床应用 | 中 | 3–5 年 |

---

## 六、EEG 验证实验设计

### 6.1 如何科学地验证脑波音乐的效果

一个严谨的脑波音乐实验需要以下要素：

| 要素 | 要求 | 说明 |
|:---|:---|:---|
| **受试者数量** | ≥20 人（最低） | 足够的统计功效 |
| **对照组** | 至少一个 | 纯音乐无双耳节拍 / 假刺激 |
| **双盲** | 受试者和分析者均不知分组 | 防止期望效应 |
| **随机交叉设计** | 每人接受所有条件 | 减少个体差异干扰 |
| **基线测量** | 刺激前 5 分钟静息态 EEG | 计算"变化量"而非绝对值 |
| **多次测量** | 刺激中 + 刺激后 5/15/30 min | 追踪持续效应 |
| **行为指标** | n-back / Stroop / 创造性任务 | 主观报告不足信 |
| **主观报告** | NASA-TLX / POMS / PANAS | 补充客观指标 |

### 6.2 EEG 分析流程

```
原始 EEG 数据
    │
    ▼
1. 预处理
    ├── 重参考（Common Average / Linked Mastoid）
    ├── 带通滤波 0.5–45 Hz
    ├── 陷波滤波 50/60 Hz（工频）
    ├── ICA 分离伪影（眼动、肌电、心跳）
    └── 目视检查 + 自动伪影拒绝
    │
    ▼
2. 频域分析
    ├── FFT / Welch 方法 → 功率谱密度（PSD）
    ├── 计算各频段相对功率
    │   Delta: 0.5–4 Hz
    │   Theta: 4–8 Hz
    │   Alpha: 8–13 Hz（或个体 IAF ± 2 Hz）
    │   Beta: 13–30 Hz
    │   Gamma: 30–45 Hz
    └── 计算 Theta/Beta 比值
    │
    ▼
3. 连通性分析
    ├── PLV（相位锁定值）
    ├── Coherence（相干性）
    └── PSI（相位斜率指数）
    │
    ▼
4. 统计检验
    ├── 配对 t 检验（条件内比较）
    ├── 重复测量 ANOVA（多条件比较）
    ├── FDR 校正（多重比较校正）
    └── 报告效应量（Cohen's d 或 partial η²）
```

---

## 七、高级制作技术

### 7.1 多频段嵌套方案

同时使用多个频率的双耳节拍/等时性脉冲，模拟自然脑波的多频段嵌套结构：

| 方案名称 | 频率组合 | 载波设置 | 目标效果 |
|:---|:---|:---|:---|
| **Theta-Gamma 嵌套** | 6 Hz + 40 Hz | 200/206 Hz（Theta）+ 400/440 Hz（Gamma） | 深度专注 + 创造性整合 |
| **Alpha-Beta 渐变** | 10 Hz → 14 Hz | 300/310 Hz → 300/314 Hz（20 min 渐变） | 从放松进入专注 |
| **三频段阶梯** | 2 Hz + 6 Hz + 14 Hz | 不同载波分层 | 睡眠 → 冥想 → 专注（完整周期） |

### 7.2 空间音频 + 脑波耦合

利用**双耳 3D 音频（HRTF）**创造空间中的声音运动，与脑波夹带协同：

| 技术 | 原理 | 脑波效应 | 实现方式 |
|:---|:---|:---|:---|
| **声源绕头旋转** | 声源以 ~10 Hz 频率绕头部旋转 | 增强 Alpha 相位锁定 | Max/MSP + HRTF |
| **左右交替脉冲** | 左右耳交替呈现脉冲（频率 = 目标脑波） | 产生节律性注意转移 | 在 DAW 中使用 LFO 控制 Pan |
| **深度变化** | 声源前后移动模拟"近-远" | 影响杏仁核警觉水平 | Reverb/Delay 参数自动化 |
| **高度维度** | 声源上下移动 | 影响顶叶空间注意 | Ambisonics 渲染 |

### 7.3 生物反馈闭环（DIY 级别）

使用消费级 EEG（如 Muse 或 OpenBCI）构建简单的闭环系统：

```
EEG 传感器 → 微控制器/电脑 → 实时频域分析 → 音乐参数调整
     ↑                                         │
     └─────────── 脑波状态反馈 ←────────────────┘
```

| 平台 | EEG 输入 | 分析软件 | 音乐输出 | 延迟 |
|:---|:---|:---|:---|:---|
| **Muse + MindMonitor + Ableton** | Muse 2 (4ch) | MindMonitor (iOS) → OSC | Ableton Live | ~200 ms |
| **OpenBCI + Python + Max/MSP** | OpenBCI (8–16ch) | Python (MNE) → OSC | Max/MSP | ~100 ms |
| **Neurosity + Node.js** | Notion (8ch) | Node.js 实时 FFT | Web Audio API | ~150 ms |

---

## 八、编解码器与音频格式要求

### 8.1 脑波音频对编解码器的敏感性

双耳节拍和等时音（Isochronic Tones）的感知依赖于**精确的频率差**和**精确的时间结构**。有损压缩可能破坏这些精细特征：

| 编解码器 | 比特率 | 频率精度 | 时间精度 | 对脑波音频的影响 |
|:---|:---|:---|:---|:---|
| **WAV (PCM, 16-bit/44.1kHz)** | 1411 kbps | 完美 | 完美 | **无影响（推荐格式）** |
| **FLAC (无损压缩)** | ~800 kbps | 完美 | 完美 | **无影响（推荐分发格式）** |
| **ALAC (Apple 无损)** | ~800 kbps | 完美 | 完美 | **无影响** |
| **AAC 256+ kbps** | 256+ kbps | 极高 | 极高 | 几乎无影响 |
| **AAC 128 kbps** | 128 kbps | 高 | 高 | 微小影响（高频细节损失） |
| **MP3 320 kbps** | 320 kbps | 高 | 高 | 微小影响 |
| **MP3 128 kbps** | 128 kbps | 中 | 中 | **可能影响双耳差频感知** |
| **MP3 64 kbps** | 64 kbps | 低 | 低 | **双耳节拍显著退化** |
| **Ogg Vorbis 128+ kbps** | 128+ kbps | 高 | 高 | 影响较小 |

### 8.2 关键技术参数

| 参数 | 推荐值 | 原因 |
|:---|:---|:---|
| **采样率** | ≥ 44.1 kHz（推荐 48 kHz） | 确保高频泛音完整 |
| **位深度** | ≥ 16-bit（推荐 24-bit 混音） | 动态范围 > 96 dB |
| **声道** | **立体声**（双耳节拍必须；单声道无效） | 左右耳不同频率 |
| **比特率（有损）** | ≥ 192 kbps（AAC/MP3） | 保留差频精度 |
| **抖动（Jitter）** | < 1 ms | 避免时间模糊 |

### 8.3 平台限制与对策

| 平台 | 格式 | 比特率 | 声道处理 | 脑波音频兼容性 |
|:---|:---|:---|:---|:---|
| **Spotify** | Ogg Vorbis | 96–320 kbps（付费最高） | 立体声保留 | ★★★☆☆（高比特率可用） |
| **Apple Music** | AAC-ALAC | 256 kbps–无损 | 立体声保留 | ★★★★☆ |
| **YouTube** | AAC/Opus | ~128–256 kbps | 立体声保留 | ★★★☆☆ |
| **Bandcamp** | FLAC/MP3 | 无损可选 | 立体声保留 | ★★★★★ |
| **SoundCloud** | Opus 64 kbps | 64 kbps | 立体声（可能降质） | ★★☆☆☆（不推荐） |
| **自托管 Web** | FLAC/WAV | 无损 | 取决于实现 | ★★★★★ |

> **注意**：某些平台的**音量标准化（Loudness Normalization）**（如 Spotify 的 -14 LUFS）会改变音频动态范围，但不会影响双耳差频的频率关系。

---

## 九、耳机选择指南

### 9.1 脑波音频对耳机的要求

| 要求 | 原因 | 推荐规格 |
|:---|:---|:---|
| **立体声声道分离度** | 双耳节拍要求左右耳完全独立 | > 40 dB 分离度 |
| **频率响应平坦** | 不应有频段放大/衰减 | 20 Hz–20 kHz ± 3 dB |
| **低失真（THD）** | 高失真可能产生伪谐波 | < 1% THD @ 1 kHz |
| **佩戴舒适（长时间）** | 脑波音频通常 20–60 分钟 | < 300 g（头戴）；符合人体工学（入耳） |
| **被动隔音** | 减少环境噪声干扰 | > 15 dB 隔音（推荐 > 25 dB） |

### 9.2 耳机类型比较

| 类型 | 声道分离 | 低频响应 | 舒适度 | 隔音 | 推荐 | 代表产品 |
|:---|:---|:---|:---|:---|:---|:---|
| **开放式头戴** | 优 | 弱 | 高 | 差 | 不推荐（环境干扰） | HD 600 |
| **封闭式头戴** | 优 | 强 | 中 | 中 | ★★★★☆ | ATH-M50x, DT 770 |
| **入耳式（IEM）** | 优 | 强 | 高 | 强 | ★★★★★ | Etymotic ER3, Shure SE215 |
| **半入耳式** | 良 | 中 | 高 | 差 | ★★★☆☆ | AirPods（非 Pro） |
| **骨传导** | 极差 | 极弱 | 最高 | 无 | ★☆☆☆☆（双耳节拍无效） | Shokz |
| **扬声器** | 极差 | 视扬声器 | N/A | 无 | ★☆☆☆☆（双耳节拍无效） | — |

> **关键**：双耳节拍**必须使用耳机**，扬声器播放时左右声道会互相串扰，差频效果完全消失。骨传导耳机无法呈现双耳节拍。等时音（Isochronic Tones）和噪声色彩则不受此限制。

---

## 十、母带标准与响度规范

### 10.1 脑波音频的响度特殊性

| 参数 | 音乐行业标准 | 脑波音频推荐 | 原因 |
|:---|:---|:---|:---|
| **LUFS（Integrated）** | -14 LUFS（Spotify） | **-20 ~ -16 LUFS** | 脑波音频音量应较低，避免听觉疲劳 |
| **True Peak** | -1 dBTP | **-2 dBTP** | 留更多余量；突发脉冲可能有高瞬态 |
| **动态范围（LRA）** | 5–10 LU | **10–20 LU** | 保留渐变/脉冲的动态对比 |
| **响度一致性** | 专辑内 ± 1 LU | 文件间 ± 2 LU | 不同用途（专注/睡眠）可有不同响度 |

### 10.2 脑波音频母带检查清单

| 检查项 | 工具 | 通过标准 |
|:---|:---|:---|
| **LUFS 测量** | Youlean Loudness Meter / iZotope Insight | -20 ~ -16 LUFS |
| **True Peak** | 同上 | < -2 dBTP |
| **频谱分析** | SPAN / Voxengo | 载波和差频清晰可见 |
| **声道分离测试** | 分别独奏左右声道 | 左右载波频率差异确认 |
| **相位相关度** | Phase Correlation Meter | 低频段接近 0（正常，双耳差频所致） |
| **响度曲线匹配** | 参考专业脑波音频 | 与 Brain.fm / Endel 的响度曲线对比 |

---

## 十一、移动端与 Web 开发

### 11.1 Web Audio API 实现

```javascript
// 最小化双耳节拍生成器（Web Audio API）
const ctx = new AudioContext();
const merger = ctx.createChannelMerger(2);

// 左耳: 载波 200 Hz
const oscL = ctx.createOscillator();
oscL.frequency.value = 200;
const gainL = ctx.createGain();
gainL.gain.value = 0.3;
oscL.connect(gainL);
gainL.connect(merger, 0, 0);

// 右耳: 载波 200 + 10 Hz = 210 Hz
const oscR = ctx.createOscillator();
oscR.frequency.value = 210;
const gainR = ctx.createGain();
gainR.gain.value = 0.3;
oscR.connect(gainR);
gainR.connect(merger, 0, 1);

merger.connect(ctx.destination);
oscL.start();
oscR.start();
```

### 11.2 跨平台注意事项

| 问题 | iOS Safari | Android Chrome | 桌面浏览器 | 解决方案 |
|:---|:---|:---|:---|:---|
| **AudioContext 需用户交互** | 是 | 是 | 部分 | 在 touch/click 事件中 `ctx.resume()` |
| **后台播放** | 有限（需 PWA/Web Audio hack） | 有限 | 支持 | 考虑原生 App |
| **音频延迟** | 10–30 ms | 20–50 ms | 5–10 ms | 对脑波音频影响不大（非实时交互） |
| **采样率** | 44.1/48 kHz | 44.1/48 kHz | 44.1/48 kHz | 均满足要求 |
| **蓝牙编解码器** | AAC | SBC/AAC/LDAC | 视设备 | AAC 可能损失高频细节 |

### 11.3 原生 App 推荐方案

| 方案 | 语言 | 音频引擎 | EEG 集成 | 跨平台 |
|:---|:---|:---|:---|:---|
| **Flutter + just_audio** | Dart | just_audio + Custom Native | 通过 BLE 插件 | iOS/Android |
| **React Native + react-native-audio-api** | JavaScript | 自定义 Audio API | 通过 BLE 库 | iOS/Android |
| **Swift (iOS) / Kotlin (Android)** | 原生 | AVAudioEngine / Oboe | CoreBluetooth / BLE | 单平台 |
| **Unity** | C# | FMOD / Wwise | 通过 SDK | 全平台 |

---

## 参考文献

1. Garcia-Argibay, M., et al. (2019). Efficacy of binaural auditory beats in cognition, anxiety, and pain perception: A meta-analysis. *Psychological Research*, 83(2), 357–372.
2. Oster, G. (1973). Auditory beats in the brain. *Scientific American*, 229(4), 94–102.
3. Tsai, L. H., et al. (2016). Gamma frequency neural stimulation attenuates amyloid load. *Nature*, 540(7632), 230–235.
4. Vernon, D., et al. (2014). Tracking EEG changes in response to alpha and beta binaural beats. *International Journal of Psychophysiology*, 93(1), 134–139.
5. Ngo, H. V., et al. (2013). Auditory closed-loop stimulation of the sleep slow oscillation enhances memory. *Neuron*, 78(3), 545–553.
6. Picton, T. W., et al. (2003). Human auditory steady-state responses. *Audiology*, 42(5), 255–268.
7. ITU-R BS.1770-5 (2023). Algorithms to measure audio programme loudness and true-peak audio level. *International Telecommunication Union*.
8. AES TD1007 (2020). Recommendation for loudness of audio streaming and music download services. *Audio Engineering Society*.

---

| 文档路径 | 内容关联 |
|:---|:---|
| [../02-Brainwave-Entrainment-Technologies/brainwave-entrainment-technologies.md](../02-Brainwave-Entrainment-Technologies/brainwave-entrainment-technologies.md) | 夹带技术的科学原理 |
| [../01-Brainwave-Neuroscience-Fundamentals/brainwave-neuroscience-fundamentals.md](../01-Brainwave-Neuroscience-Fundamentals/brainwave-neuroscience-fundamentals.md) | BCI 与源定位的神经科学基础 |
| [../../06-Music-Technology/03-Music-Production-Software/01-DAW/daw-overview.md](../../06-Music-Technology/03-Music-Production-Software/01-DAW/daw-overview.md) | DAW 数字音频工作站概述 |
| [../../06-Music-Technology/](../../06-Music-Technology/) | 音频技术完整参考 |
