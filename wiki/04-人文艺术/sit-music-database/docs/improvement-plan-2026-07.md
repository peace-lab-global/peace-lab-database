# 综合改进实施方案 — 2026-07

> 本方案基于 [`project-assessment-2026-07.md`](./project-assessment-2026-07.md) 及 2026-07-29 全面复评结论制定，与历次评估文档（[`completeness-assessment-2026-06.md`](./completeness-assessment-2026-06.md)、[`content-evaluation-2026-06.md`](./content-evaluation-2026-06.md)）形成"诊断 → 处方"闭环。
>
> **定位**：可直接执行的工程与内容建设蓝图，所有任务均给出交付物、验收标准与优先级。

---

## 一、总纲

### 1.1 现状基线（2026-07-29 复评数据）

| 指标 | 数值 |
|:---|:---|
| 内容文档 | 1,359 篇 / 16.45 MB |
| Frontmatter 覆盖率 | 99.9% |
| 参考文献覆盖率 | **31.4%**（427 篇） |
| related 字段覆盖率 | 63.8%（867 篇） |
| validate.py | 0 ERROR / **180 WARNING** |
| 模块失衡度 | 04（600 篇）: 00（6 篇）= **100 : 1** |
| 院校课程匹配度（估算） | **30–35%** |
| 综合评级 | **B−**（2.72 / 4.0） |

### 1.2 改进目标（12 个月）

| 维度 | 现状 | 目标 |
|:---|:---:|:---:|
| 院校课程匹配度 | 30–35% | **≥ 60%** |
| 参考文献覆盖率 | 31.4% | **≥ 70%** |
| related 覆盖率 | 63.8% | **≥ 90%** |
| validate WARNING | 180 | **0** |
| 知识链路（cross-references） | 9 条 | **≥ 30 条** |
| 综合评级 | B− | **A−** |

### 1.3 五项设计原则

1. **基础先行**：优先补强 00/01/03 基础理论纵深，扭转"倒金字塔"结构，对齐专业院校"乐理→和声→曲式→复调→配器"的课程主线。
2. **架构兼容**：所有新增内容纳入现有 15 大模块 + Appendix 框架，不新增顶级编号（12/13 维持保留位）；确需扩展时优先在模块内部增设子目录。
3. **学术底线**：新增文档强制参考文献 ≥ 3 条（Chicago 格式）；理论类文档强制谱例或结构图示。
4. **中西并重**：每个理论主题同时覆盖西方体系与中国传统体系（如：大小调 vs 宫调、功能和声 vs 五声性和声处理），杜绝"西方理论 + 中国点缀"。
5. **校验驱动**：一切质量要求落实为 validate.py 可机检规则 + CI 门禁，不依赖人工自觉。

---

## 二、P0 阶段：结构性补强（第 1–2 月）

### P0-1 基础理论纵深工程 ⭐ 核心

**目标**：00 模块 6 → 22 篇；03 模块 12 → 35 篇；院校匹配度 30% → 55%。

#### 00-Music-Fundamentals 扩充清单（新增 16 篇）

| 子目录 | 新增文档 | 中西对照要点 |
|:---|:---|:---|
| 01-Notation | `score-reading-practice.md`（读谱实战）、`jianpu-and-gongche.md`（简谱与工尺谱） | 五线谱 vs 简谱/工尺谱记谱逻辑 |
| 02-Intervals | `interval-ear-training-guide.md`（音程听辨方法） | 十二平均律 vs 五度相生律/纯律 |
| 03-Keys-and-Tonality | `church-modes.md`（教会调式）、`chinese-pentatonic-modes.md`（中国五声调式与宫调体系）、`key-relationships.md`（调关系与转调基础） | 雅乐/清乐/燕乐音阶、同宫系统 |
| 04-Time-Signatures-and-Tempo | `rhythm-patterns.md`（节奏型分类大全）、`banqiang-and-banshi.md`（板腔体与板式） | 西方节拍层级 vs 板眼体系 |
| 05-Musical-Terms | （已有术语大全，扩充至含爵士/电子术语） | — |
| **06-Harmony-Primer（新建）** | `harmony-introduction.md`（和声学导论）、`consonance-dissonance.md`（协和理论） | 为 03/02 和声深造铺路 |
| **07-Melody-Basics（新建）** | `melody-writing-basics.md`（旋律基础）、`chinese-melodic-idioms.md`（中国旋法特征：腔音、润腔） | 线性思维 vs 和声思维 |
| **08-Exercises（新建）** | `fundamentals-exercises-level1/2/3.md`（三级配套练习与自测题） | 落实 difficulty 分级 |

#### 03-Composition-and-Music-Theory 扩充清单（新增 23 篇）

| 子目录 | 新增文档（每篇 ≥ 3000 字 + 谱例） |
|:---|:---|
| 02-Harmony | `four-part-writing.md`（四部和声写作）、`functional-harmony-progressions.md`（功能和声进行）、`chromatic-harmony.md`（半音化和声）、`20th-century-harmony.md`（20世纪和声）、`pentatonic-harmony.md`（五声性和声：中国作品的和声处理）、`jazz-harmony-bridge.md`（爵士和声衔接篇，链接 14 模块） |
| 03-Form-and-Analysis | `binary-ternary-forms.md`、`sonata-form.md`、`rondo-and-variations.md`、`chinese-forms.md`（曲牌体/板腔体/多段体）、`analysis-methodology.md`（申克/结构分析方法导论） |
| 04-Orchestration | `string-writing.md`、`wind-brass-writing.md`、`chinese-orchestra-orchestration.md`（民族管弦乐配器） |
| 05-Counterpoint | `species-counterpoint.md`（分类对位法）、`fugue-writing.md`（赋格写作）、`invertible-counterpoint.md` |
| 06-Modern-Composition | `serialism.md`、`spectral-music.md`、`minimalism-techniques.md` |
| 09-Songwriting | `chinese-lyric-writing.md`（中文歌词声调与韵律）、`melody-lyric-matching.md` |
| **10-Analysis-Casebook（新建）** | `case-beethoven-op27no2.md`、`case-erquan-yingyue.md`（二泉映月分析）等分析案例库（首批 4 篇，中西各半） |

**验收标准**：validate.py 通过；每篇含 frontmatter、双语术语、≥1 谱例（ASCII/图片/MusicXML 引用）、≥3 条参考文献、related ≥ 3 条；INDEX.md 与 taxonomy.yaml 同步注册。

### P0-2 参考文献与学术规范体系

| 任务 | 交付物 |
|:---|:---|
| 制定引用规范 | `_meta/citation-style.md`：Chicago（注释-书目制）为主，中文文献用 GB/T 7714 对照示例；音像资料/网络资源引用格式 |
| 模板升级 | 全部 16 个模板追加"## 参考文献"必备章节与格式示例 |
| 机检落地 | validate.py 新增规则：`theory/history/pedagogy` 类文档缺参考文献章节 → WARNING（过渡期）→ 3 个月后升级为 ERROR |
| 存量回补 | 优先为 00/01/03/04 学科理论类文档（约 120 篇）补参考文献，人物档案类延后 |

### P0-3 技术债清零

| 任务 | 明细 |
|:---|:---|
| 删除重复文件 | `docs/CHANGELOG 2.md`、`02-Music-Performance/06-Percussion/04-Drum-Set/drum-set 2.md` |
| 修复 glossary 错误 | 第 72 行 `en:宗教 solemnemente` 编辑残留 |
| 清理 180 条 WARNING | 将 `analysis`→`theory`、`institution`→`industry` 等漂移 category 归并；确需保留的（如 `clinical`）正式写入 content-schema.md 与 validate.py 白名单 |
| 修正 README 滞后 | 状态表更新至 1,359 篇；14-Jazz（15 篇）/15-Rock（12 篇）状态从"🏗️ 骨架"改为"🟡 建设中" |
| 命名规范化 | `07-Ensembles-and-ensembles` → `07-Ensembles-and-Combos`，同步更新全部引用 |
| difficulty-levels 补全 | 补充 10/11/14/15 模块默认难度定义 |

### P0-4 工程化从零到一

| 任务 | 交付物 |
|:---|:---|
| CI 门禁 | `.github/workflows/validate.yml`：PR/push 触发 `python scripts/validate.py --quiet`，ERROR 即失败 |
| validate.py 增强 | ① 校验 `related:` 字段路径有效性；② 校验 taxonomy.yaml 注册一致性（叶目录级）；③ `--stats` 输出参考文献/related 覆盖率趋势 |
| 提交规范执行 | CI 增加 commit message 格式检查（Conventional Commits），终结 "update" 式提交 |
| Web 构建验证 | CI 增加 `npm run build` 冒烟任务，防止 web/ 回归 |

---

## 三、P1 阶段：深度与广度补强（第 3–4 月）

### P1-1 视唱练耳实操化（01 模块 8 → 25 篇）

对齐院校四学期视唱练耳课程：

| 子目录 | 新增内容 |
|:---|:---|
| 01-Pitch-Training | 分级音程/音阶听辨训练（3 级）、固定唱名 vs 首调唱名专题 |
| 02-Rhythm-Training | 分级节奏视奏材料（3 级）、复合节拍与混合节拍训练、中国锣鼓经节奏专题 |
| 03-Melodic-Dictation | 分级旋律听写方法（3 级，含五声性旋律听写） |
| 04-Harmonic-Ear-Training | 和弦性质听辨、和声进行听辨、爵士和声听辨（衔接 14 模块） |
| 05-Score-Reading | 移调乐器读谱、总谱读法入门 |
| **06-Solfege-Systems（新建）** | 柯达伊手势、数字谱视唱、中西视唱体系比较 |

每篇配套 `_assets/audio-examples/` 音频示例引用位（见 P2-1），先行以谱例 + 在线资源链接过渡。

### P1-2 学科理论纵深（04 模块洼地填平）

| 子模块 | 现状 | 目标 | 新增方向 |
|:---|:---:|:---:|:---|
| 04-Music-Aesthetics | 6 篇 | 12 篇 | 汉斯立克形式主义、中国古代乐论（《乐记》《溪山琴况》）、现象学美学深化 |
| 05-Ethnomusicology | 5 篇 | 12 篇 | 田野工作方法论、记谱与转写技术、中国民族音乐学（王光祈—杨荫浏脉络）、应用民族音乐学 |
| 06-Music-Sociology | 5 篇 | 10 篇 | 布尔迪厄趣味理论、场景理论（Scene Theory）、中国音乐产业社会学 |
| 07-Music-Psychology | 5 篇 | 12 篇 | 音乐期待理论（Huron/Meyer）、绝对音感研究、表演心理学、实验设计方法论 |
| 11-Music-Philosophy | 5 篇 | 8 篇 | 音乐本体论、音乐与情感哲学（衔接美学） |
| 01-Chinese-Music-History | 3 篇 | 12 篇 | 按断代扩充：先秦礼乐、汉唐乐府与燕乐、宋元词乐与戏曲、明清俗乐、近现代新音乐运动 |

### P1-3 中国音乐理论专项 ⭐ 本土化核心

**新建 `04-Musicology/18-Chinese-Music-Theory/`**（顶级模块架构不变，模块内扩展）：

| 文档 | 内容 |
|:---|:---|
| `chinese-tuning-systems.md` | 三分损益法、纯律、十二平均律（朱载堉）源流 |
| `gongdiao-system.md` | 宫调理论体系（八十四调、燕乐二十八调） |
| `qupai-and-banqiang.md` | 曲牌体与板腔体结构原理 |
| `guqin-notation-and-aesthetics.md` | 减字谱与古琴美学 |
| `chinese-opera-music.md` | 戏曲音乐结构（京剧/昆曲声腔体系） |
| `folk-song-color-areas.md` | 民歌色彩区划分 |
| `chinese-instruments-classification.md` | 八音分类法 vs H-S 分类法 |

同步在 00/03 模块的对应西方理论文档中建立双向 related 链接，形成"中西对照"知识网络。

### P1-4 元数据体系升级

| 组件 | 升级内容 |
|:---|:---|
| glossary.yaml → v3.0 | 400 → **1,000+ 条**：新增爵士（swing/comping/voicing）、电子（drop/build-up/sidechain）、摇滚、制作术语分类；新增中国音乐术语分类（板眼/润腔/散板等）；每条增加简明释义字段 |
| cross-references.yaml → v2.0 | 9 → **30+ 条链路**：新增"中西音乐理论对照""视唱练耳进阶""中国音乐史纵览""音乐心理学研究""从乐理到爵士和声"等；12 → 25 组跨模块关联 |
| content-schema.md → v2.0 | 补全 person/label/documentary/event/foundation 5 种 category 的结构定义；收录 P0-3 归并后的最终 category 白名单 |
| taxonomy.yaml → v3.0 | 注册全部新增子目录；增加 `status` 字段（active/growing/skeleton）供 README 状态表自动生成 |

### P1-5 高体量子模块治理

- **06/12-EDM（358 篇）**：不拆出顶级模块（保持架构稳定），但建立独立三级索引 `12-EDM/INDEX.md`（按流派/地域/年代三维导航），主 INDEX.md 仅保留入口。
- **04/13 华语流行（62 篇）、04/14 摇滚金属（76 篇）**：同样建立子模块级 INDEX，主索引减负。
- INDEX.md 覆盖策略调整：主索引覆盖全部**目录级**条目 + 各子模块 INDEX 覆盖**文档级**条目，实现 100% 可发现性。

---

## 四、P2 阶段：可用性与体验升级（第 5–8 月）

### P2-1 多媒体资源体系

| 任务 | 明细 |
|:---|:---|
| 音频示例库 | `_assets/audio-examples/` 建立结构化目录：`intervals/`（25 个音程示例）、`chords/`（和弦性质）、`rhythms/`（节奏型）、`forms/`（曲式片段）、`chinese/`（五声调式/板式示例）；采用开源/自制 MIDI 渲染，标注 CC 许可 |
| 谱例规范 | `_meta/notation-assets-guide.md`：优先 ABC notation/MusicXML 源文件 + SVG 渲染，保证可维护性 |
| 嵌入规范 | 理论类文档"每个核心概念 ≥ 1 个可听示例"写入 content-schema.md |

### P2-2 Web 端功能升级（web/）

| 功能 | 技术方案 |
|:---|:---|
| 全文搜索 | 集成 Pagefind（静态站点友好、中文分词可用） |
| 三维筛选 | 按模块 / difficulty / tags 筛选页，利用现有 frontmatter |
| 学习路径页 | 将 cross-references.yaml 渲染为交互式路径图（8 方向 × 3 难度轨道） |
| 关联推荐 | 文章页底部渲染 related 字段 + 同 tags 推荐 |
| 修复既有问题 | 移除死代码 `utils/links.ts` 或正式接入；content loader 迁回 Astro 标准 content collections；补 Vitest 基础测试 |

### P2-3 难度渐进路径落地

- 新建 `docs/learning-tracks.md`：**三轨制**导航
  - 🟢 零基础轨：00 → 01 → 10-Playlist 入门歌单 → 02 乐器选择
  - 🟡 进阶轨：03 和声/曲式 → 04 音乐史 → 14/15 风格学院
  - 🔴 专业轨：04 学科理论 → 03 分析案例库 → 研究方法论
- README 学习路径图增加难度色彩标注；Web 端首页提供三轨入口。

### P2-4 模板改进落地（清偿 TEMPLATE_IMPROVEMENT_ANALYSIS 欠账）

执行 12 项待办中的 P0/P1 级 8 项，重点：

1. person 类模板增加"代表作品解析"必备章节（含 1–2 部作品的结构/风格分析）
2. instrument 模板增加"分阶段学习指南"（入门/进阶/精通三段）
3. theory 模板增加"比较分析表"与"常见误区"章节
4. technology 模板增加"实操工作流"章节
5. 更新 TEMPLATE_IMPROVEMENT_ANALYSIS.md 执行记录表状态

### P2-5 Playlist 模块激活

- 清理 50 个 <1KB stub：合并为"每子分类 1 个精编歌单"（约 25 个高质量歌单），每单含 15–30 曲目 + 选曲逻辑说明 + 关联知识文档链接。
- 建立"歌单 ↔ 知识文档"双向引用（如"巴洛克入门歌单"↔ 西方音乐史巴洛克篇）。

---

## 五、P3 阶段：长期生态建设（第 9–12 月）

| 编号 | 任务 | 交付物与说明 |
|:---:|:---|:---|
| P3-1 | 内容评审机制 | `docs/review-process.md`：三级评审（自检 checklist → 交叉互审 → 领域标注）；frontmatter 增加 `reviewed: true/false` 字段，Web 端展示"已审核"徽章 |
| P3-2 | 院校课程映射 | `docs/curriculum-mapping.md`：以中央院/上音/伯克利本科大纲为参照，逐课程列出本库对应文档清单与覆盖率，缺口自动成为创作待办 |
| P3-3 | 社区贡献机制 | GitHub Issue/PR 模板、`good-first-doc` 标签清单（从 pending-deadlinks 生成）、贡献者名单 |
| P3-4 | 结构化数据输出 | `scripts/export.py`：将 frontmatter + glossary + taxonomy 导出为 JSON 数据集，支撑第三方应用与检索 |
| P3-5 | 英文版试点 | 00 模块 + 中国音乐理论专项（18 子模块）优先英译——后者是国际用户最稀缺的差异化内容 |
| P3-6 | 音乐 AI 前沿追踪 | 06/09-AI-and-Music 扩充至 10 篇：生成模型原理、AI 作曲工具评测、训练数据版权、AI 音乐伦理；LATEST_TRENDS.md 建立季度更新机制 |

---

## 六、里程碑与验收

| 里程碑 | 时间 | 关键验收指标 |
|:---|:---|:---|
| M1：基线达标 | 第 2 月末 | 技术债清零（0 WARNING、无重复文件）；CI 上线；00 模块 22 篇、03 模块 35 篇；citation-style.md 发布 |
| M2：深度补强 | 第 4 月末 | 01 模块 25 篇；04 洼地子模块全部 ≥ 8 篇；中国音乐理论专项 7 篇上线；glossary 1,000+ 条；链路 30+ 条 |
| M3：体验升级 | 第 8 月末 | Web 搜索/筛选上线；音频示例库首批 100+ 个；三轨学习路径发布；Playlist 无 stub |
| M4：生态成型 | 第 12 月末 | 评审机制运转（核心模块 reviewed ≥ 80%）；课程映射覆盖率 ≥ 60%；参考文献覆盖率 ≥ 70%；综合评级复评 A− |

每个里程碑完成后：更新 `docs/CHANGELOG.md`、README 状态表、运行 `validate.py --stats` 存档指标趋势。

---

## 七、风险与兼容性说明

| 风险 | 缓解措施 |
|:---|:---|
| 内容产能不足，基础理论写作门槛高 | 优先复用已验证的"骨架 → 深度伴侣文"两段式生产模式（06 模块已验证）；每篇先出 3000 字合格版，再迭代 |
| category 归并引发大规模 frontmatter 变更 | 编写一次性迁移脚本 + validate.py 全量回归，单独 PR 审查 |
| 目录重命名（Ensembles）破坏外部链接 | 全库 grep 更新引用 + validate.py 死链检测兜底；CHANGELOG 记录 |
| Web 端重构引入回归 | CI 构建冒烟 + 迁移前后页面数对比 |
| 12/13 编号保留位与 04 内部编号冲突认知混乱 | 维持现状不动；在 CONTRIBUTING.md 强化双层编号图解 |

---

## 八、与差异化定位的呼应

本方案各阶段均服务于既定定位——**"面向中文世界的体系化开放音乐知识库"**：

- **P0/P1 基础理论 + 中国音乐理论专项** → 构筑 Grove/Berklee 不具备的"中文原生 + 中西对照"壁垒
- **P2 三轨路径 + 多媒体** → 区别于百科类资源的"可学习性"
- **P3 课程映射 + 结构化输出** → 面向教育机构与开发者的采用通道

---

## 九、附录：顶级音乐院校课程体系对标

> 对标样本：茱莉亚学院（Juilliard，古典表演传统）、柯蒂斯音乐学院（Curtis，精英表演培养）、伯克利音乐学院（Berklee，当代/流行/制作体系）、中央音乐学院（中国体系参照）。

### 9.1 四校核心必修体系 vs 本库模块映射

| 院校核心课程域 | Juilliard/Curtis 典型设置 | Berklee 典型设置 | 本库对应模块 | 当前匹配度 | 本方案响应 |
|:---|:---|:---|:---|:---:|:---|
| 音乐理论主干 | Music Theory I–IV（四学期连续，含四部和声、半音化和声、后调性） | Harmony 1–4 + Arranging | 00 + 03/02 | ≈15% | P0-1：和声 6 篇递进链条（四部→功能→半音化→20世纪） |
| 视唱练耳 | Ear Training I–IV（与理论同步四学期） | Ear Training 1–4 + Solfege | 01 | ≈25% | P1-1：扩至 25 篇，三级分级训练体系 |
| 曲式与分析 | Form & Analysis（含申克分析入门） | Tonal Analysis / Contemporary A&R | 03/03 + 03/10（新建案例库） | ≈10% | P0-1：曲式 5 篇 + 分析案例库首批 4 篇 |
| 复调/对位 | Counterpoint（分类对位→赋格） | Counterpoint in Jazz Composition | 03/05 | ≈10% | P0-1：分类对位/赋格/可动对位 3 篇 |
| 音乐史 | Music History I–II + 断代专题 | History of Western Music / Pop & Rock History | 04/01+02+09+14 | ≈70% | 已达标；中国音乐史断代扩充见 P1-2 |
| 主修器乐/声乐 | 一对一 Studio + Studio Class | Private Instruction + Labs | 02 | ≈60%（档案强、技法教学弱） | P2-4：instrument 模板增"分阶段学习指南"章节 |
| 合奏/室内乐 | Orchestra / Chamber Music（每学期） | Ensembles（300+ 个） | 02/07+08、14/07 | ≈40% | 现有框架够用，逐步加深 |
| 即兴与当代实践 | （Juilliard Jazz 独立体系） | Improvisation、Modern Production | 14 + 15 + 06 | ≈35% | 14/15 模块持续扩充，对标 Berklee 课程地图 |
| 音乐制作与工程 | （非核心） | MP&E 专业完整体系 | 06/01+02+05+11 | ≈55% | 骨干已有，深度伴侣文模式继续 |
| 音乐商业 | （选修） | Music Business/Management 专业 | 07 | ≈40% | P1 后排，非短期重点 |
| 教育学/教学法 | Pedagogy（研究生层） | Music Education 专业 | 05 | ≈50% | P1 选择性加深 |
| 中国音乐理论（中央院特有） | 中国传统音乐理论、民族音乐概论 | — | 04/18（新建） | ≈5% | P1-3：专项 7 篇，本库差异化核心 |

### 9.2 对标结论（校准 P0/P1 优先级）

1. **四校共同的"理论+视唱练耳四学期连续主干"是本库最大缺口**，印证 P0-1/P1-1 的最高优先级；递进链条必须成套交付，单篇孤立文档无法支撑连续课程式学习。
2. **Berklee 模式验证了 14/15 "风格学院"架构的合理性**：当代风格以独立课程体系而非古典附属存在。扩充时应参照 Berklee 的"核心课（core）→ 专业课（concentrate）"两层结构组织每个子方向。
3. **Juilliard/Curtis 的小行制（studio）不可复制，但其"曲目驱动"可以**：以具体作品分析串联理论知识（03/10 分析案例库的设计依据）。
4. **中央院"中西双轨必修"是本库相对国际平台的结构性优势窗口**：四所国际院校均无系统中国音乐理论课程，P1-3 专项 + P3-5 英译是唯一性内容的投资。
5. **匹配度目标修正**：以四校必修域加权计算，完成 P0-1/P1-1/P1-3 后综合匹配度可达 55–60%，与第一节 12 个月目标（≥60%）一致。

### 9.3 本库不对标的院校能力（明确边界）

- 一对一器乐教学、舞台实践、合奏排练等**具身性训练**：文档库只提供方法论与曲目指引，不假装替代实践。
- 学历认证、考级体系：不自建评价体系，P3-2 课程映射仅作参照工具。

---

## 十、执行进度记录

| 日期 | 任务 | 状态 |
|:---|:---|:---|
| 2026-07-29 | P0-3 技术债清零：删除 2 个 macOS 重复文件；`07-Ensembles-and-ensembles` → `07-Ensembles-and-Combos`（含 8 处引用 + 1 处既存死链修复）；glossary 编辑残留修复（虔诚的→religioso，增补庄严地→solennemente）；category 治理 151 文件归并 + 6 个新分类转正，WARNING **180 → 0**；README 状态表更新至 1,358 篇；difficulty-levels 补全 10/11/14/15/A 模块 | ✅ 完成 |
| 2026-07-29 | P0-2 引用规范：`_meta/citation-style.md` v1.0 发布（Chicago + GB/T 7714 双轨） | ✅ 完成（模板追加与 validate 机检待后续） |
| 2026-07-29 | P0-4 工程化：`.github/workflows/validate.yml` 上线（内容校验 + 重复文件检查 + Web 构建冒烟） | ✅ 完成（related 路径校验、commit 规范检查待后续） |
| 2026-07-29 | P0-1 首批示范文档：`church-modes.md` + `chinese-pentatonic-modes.md`（含参考文献、中西对照交叉引用），已注册 INDEX.md 与 taxonomy.yaml（00-03-01/00-03-02） | ✅ 完成 |
| 2026-07-29 | 全量回归验收：`validate.py` 0 ERROR / 0 WARNING（1,360 篇受检）；README 合计更新至 1,360；CHANGELOG Unreleased 段记录本轮全部变更 | ✅ 完成 |
| 2026-07-29 | P0-1 第二批示范文档：`key-relationships.md`（调关系与转调 + 移宫犯调对照）+ `jianpu-and-gongche.md`（简谱与工尺谱），注册 00-01-01/00-03-03 节点；回归 0/0（1,362 篇受检），README 同步至 1,362 | ✅ 完成 |
| 2026-07-29 | P0-1 第三批示范文档：`rhythm-patterns.md`（节奏型四大类 + 锣鼓经对照）+ `banqiang-and-banshi.md`（板腔体与板式），注册 00-04-01/00-04-02 节点；回归 0/0（1,364 篇受检），README 同步至 1,364。至此 P0-1 扩充清单已交付 6/16 篇 | ✅ 完成 |
| 2026-08-26 | P0-1 第四批示范文档：`interval-ear-training-guide.md`（音程听辨，含律制对照）+ `score-reading-practice.md`（读谱实战，含简线互读），注册 00-01-02/00-02-01；00 模块现有五子目录全部补齐，P0-1 交付 8/16 篇 | ✅ 完成 |
| 2026-08-26 | 存量治理：根目录草稿巴赫赏析移入 03-Form-and-Analysis 并补 frontmatter（category: analysis，taxonomy 03-03-01）；DG 名录 category 漂移修正 + 2 处死链修复；README 全量同步至 1,370 篇 | ✅ 完成 |
| 2026-08-26 | P0-1 第五批示范文档（新建子目录）：`06-Harmony-Primer/`（和声学导论 + 协和理论）+ `07-Melody-Basics/`（旋律写作基础 + 中国旋法特征），注册 taxonomy 00-06/00-07；回归 0/0（1,374 篇受检）。P0-1 累计交付 12/16 篇 | ✅ 完成 |

---

*本方案为活文档，各阶段执行后在对应章节标注完成状态，重大调整记入 CHANGELOG。*
