# GTM Phase 0 — 30 天落地清单

> **目标**：把"可被传播的资产"全部备齐，埋点先行，建立激活基线。
> **退出门槛**：埋点全通 · 50 人 waitlist · Landing Page 转化率基线建立。
> **未达门槛**：延长当前阶段、复盘归因，绝不带病进入 Phase 1。

> 完整商业化策略见 `GTM/index.html` 第 04–11 节。

---

## 0. 同步资产

| # | 任务 | Owner | Due | 验收 |
|---|------|-------|-----|------|
| 0.1 | 确认 README/GTM/CHANGELOG 已统一为 **Brain DB** 命名 | — | ✅ | grep 全仓库无 FightBrain |
| 0.2 | 把 GTM/index.html 04 节定位文案复制到 Landing Page hero | — | W1 D2 | Hero 三句话过 3 遍朗读 |
| 0.3 | 全渠道话术表（中文 / 英文 / 开发者 / HR 各 1 版） | — | W1 D3 | 一份共享 Doc |

---

## 1. Landing Page（W1–2）

最小 MVP，单页 Next.js 或 Astro 静态站，二选一：

- **Astro**（推荐）：仓库 `web/landing/` 子目录，零 JS 即可；SEO 友好
- **Vite + React**：复用 web/ 现有工具链但体积更大

### 区块（顺序固定）

| 区块 | 内容来源 | 验收 |
|------|---------|------|
| Hero | GTM 04 节定位文案 + 三句 elevator | 5 秒读懂"做什么/为谁/为什么可信" |
| 4 大模式卡片 | GTM 01 节 BrainPedia / MindMap / Focus / Assess | 4 张卡，含 1 句价值主张 |
| 72 张卡片示例（3–6 张） | 截屏 BrainPedia 详情侧栏 | 真截图、不用 mock |
| 9 条学习路径列表 | corpus/learning-paths.json | 路径名 + 卡片数 + 预估时长 |
| 三条护城河 | GTM 05 节末段 | 循证 / 语料飞轮 / 本地优先 |
| Pricing 简版 | GTM 06 节 Free / Pro / Team | 标"Pro 即将开放" |
| Footer | 仓库链接 · 协议 · 邮件订阅 | mailto: + 隐私声明 |

### 技术清单

- [ ] OG 图（1200×630，复用 `web/public/favicon.svg` 配色）
- [ ] meta description / twitter card / canonical URL
- [ ] 响应式（移动端 ≤ 620px 一列）
- [ ] Lighthouse ≥ 90（性能 / SEO / a11y / best practices）
- [ ] sitemap.xml + robots.txt

---

## 2. 埋点 + 漏斗看板（W1）

### 工具

- **Plausible**（推荐，自托管 / 隐私优先 / Cookie-free，¥0 起）
- 备选：Umami 自托管、PostHog Cloud（free tier 1M events/月）

### 事件清单

| 事件 | 触发点 | 维度 |
|------|--------|------|
| `page_view` | Landing Page 进入 | referrer, locale |
| `cta_click` | "加入 waitlist" 按钮 | variant |
| `waitlist_signup` | 邮件表单提交 | source |
| `github_click` | 顶部"Star on GitHub" | — |
| `share_click` | footer 社交分享 | platform |

### 漏斗看板

三步：访问 → waitlist → GitHub star
看板上墙（Telegram 频道或每周一邮件给团队 3 人），每日查看。

---

## 3. 种子用户招募（W1–2）

### 目标：50 人 waitlist

**画像**：见 GTM 03 节"林晓"（一线产品 / 研发 / 金融） + "陈铭"（研究生/备考党）

### 招募渠道（顺序执行）

| 渠道 | 操作 | 预期 |
|------|------|------|
| 即刻 | 发"工具贴"长文 + waitlist 链接 | 25 人 |
| 少数派 | 投稿「效率工具」专栏 | 10 人 |
| 朋友圈 / 校友群 | 一对一私信邀请 30 人 | 10 人 |
| V2EX | "推广"节点发英文 demo 帖 | 5 人 |

### 招募文案模板（中文版）

> 我做了一个开源 AI 脑科学工具，72 张学术卡片 + 思维导图 + 本地优先。先招募 50 个早期用户，需求是：你愿意花 20 分钟试用，并给我 1 段不超过 100 字的反馈。赠送：终身 Pro 会员（未来上线时）。

### 招募文案模板（英文版）

> Built an open-source AI brain-science workspace: 72 evidence-backed cards × mind-map × local-first. Looking for 50 early users to try it for 20 min and reply with one paragraph of feedback. You get: lifetime Pro (when it ships).

---

## 4. 内容排期（W1 起 8 周）

每周 2 篇「如何科学 X」长文，从高频卡片改写：

| Week | 主题 | 卡片 ID | 目标关键词 |
|------|------|---------|----------|
| W1 | 如何科学提升专注力 | att-deep-work + fund-prefrontal | 科学提升专注力 |
| W1 | 睡眠不足到底毁了多少认知能力 | sleep-recovery + fund-circadian | 睡眠与认知 |
| W2 | 背了就忘？记忆的真实机制 | memory-encoding + fund-hippocampus | 记忆科学 |
| W2 | 压力管理大师（完整路径） | stress-master path | 压力管理 |
| W3 | 决策时身体在悄悄说什么 | dec-interoception | 决策心理学 |
| W3 | AI 辅助学习的双刃剑 | learn-ai-augmented-learning | AI 学习 |
| W4 | 远程工作的隐性认知代价 | collab-social-baseline | 远程工作脑科学 |
| W4 | 神经神话破除 | fund-neuro-myths | 神经神话 |

**发布平台**：公众号（主）/ 知乎（次）/ 掘金 / 个人博客 RSS

---

## 5. 激活链路优化（W2）

**北极星定义**：从打开 web 应用 → 完成第一张"卡片 → AI 导图"

**目标**：P50 < 5 分钟

### 流程走查

1. 打开 `localhost:5173` → BrainPedia 模式（默认）
2. 点开任一卡片 → 右侧导图自动定位
3. 点节点右键 → "AI 展开" → 流式生成子节点
4. ⏹ 按钮可中断，↶ 可撤销

### 优化点（按贡献排序）

| 瓶颈 | 现状 | 行动 |
|------|------|------|
| 第一次打开无引导 | 默认卡片列表，无 onboarding overlay | 加 30 秒 stepper |
| 右键菜单首次找不到 | 必须先选中再右键 | Toolbar 加"AI 展开"快捷按钮 |
| AI 展开响应慢 | SSE 流式但首 token ~3s | 加骨架屏 + "正在思考…" |
| Ollama 检测失败 | 用户手动填 URL | 首次进入检测 `localhost:11434` 自动填 |

---

## 6. Launch Kit 草稿（W2–3）

发布日需要：

- [ ] Product Hunt 文案（英文 ≤ 260 字符 tagline）
- [ ] 30 秒产品 GIF（导出 mindmap → BrainPedia 联动 → AI 展开 → 导出 PNG）
- [ ] 媒体清单 30 家（中文 20 / 英文 10），含联系方式
- [ ] KOL 联创候选 10 位（脑科学 5 + 效率 5）
- [ ] 创始人 1 分钟语音版自我介绍（公众号 / 视频号）

---

## 7. GitHub 打磨（W2）

| 项 | 行动 |
|----|------|
| README 首屏 | 加 hero GIF + "What · Why · How" 三段 |
| README Roadmap | 把 Phase 8 进度表从 GTM/README.md 摘过去 |
| good first issue | 标记 5 个简单 issue：`docs:` / `a11y:` / `i18n:` |
| Discussion 区 | 开 3 个 sticky：Roadmap / 反馈 / 招募 |
| Star 徽章 | 头部加 GitHub stars 计数 |
| Contributors | 加 All Contributors 规范 |

---

## 8. 定价灰度评审（W3）

Pro ¥25/月灰度技术评审：

- [ ] 计费链路：Stripe / Creem / LemonSqueezy？
- [ ] 灰度开关：localStorage flag + 后端灰度（A/B）？
- [ ] 退款策略：14 天无理由
- [ ] 发票：先支持个人（电子发票）；企业版延后

> Phase 3 才启动收钱，本清单只做"技术就位"，不开始收费。

---

## 9. 退出门槛 checklist

Phase 0 → Phase 1 必须**全部满足**：

- [ ] Landing Page 上线，URL 可被 SEO 抓取
- [ ] 埋点看板显示 7 天 UV / waitlist 转化率基线（数字本身不重要，**有数据**才重要）
- [ ] waitlist ≥ 50 人
- [ ] 内容产出 ≥ 5 篇
- [ ] GitHub README + Roadmap 翻新
- [ ] Launch Kit 初稿完成
- [ ] 1 段 100 字反馈 ≥ 10 份（来自种子用户）

**任意一项未达**：延长 Phase 0 一周，复盘归因（哪条文案 / 哪个渠道 / 哪个时段转化最低），改完再启动 Phase 1。

---

## 附：每周复盘模板

```markdown
## W{N} 复盘 · {日期}

### 数字
- UV: ___
- waitlist 新增: ___
- GitHub stars 新增: ___
- 转化率（UV→waitlist）: __%

### 这一项失败
- 原因：
- 行动：

### 这一项成功
- 复制条件：

### 下周 3 件事
1.
2.
3.
```

---

> **最后一条原则**：发布日 = 你愿意把这页文案写进自己 LinkedIn 简介的那一天。未达就继续打磨。