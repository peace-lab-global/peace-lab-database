import { useCallback } from 'react'
import type { MindMapNode } from '@/types'
import { createNode, createRootNode } from '@/utils/treeUtils'

export interface Template {
  id: string
  name: string
  nameEn: string
  icon: string
  description: string
  descriptionEn: string
  category: 'general' | 'brain'
  build: (lang: 'zh' | 'en') => MindMapNode
}

const templates: Template[] = [
  {
    id: 'blank',
    name: '空白脑图',
    nameEn: 'Blank Mind Map',
    icon: '📄',
    description: '从零开始',
    descriptionEn: 'Start from scratch',
    category: 'general',
    build: () => createRootNode('New Idea'),
  },
  {
    id: 'brainstorm',
    name: '头脑风暴',
    nameEn: 'Brainstorm',
    icon: '💡',
    description: '自由发散创意',
    descriptionEn: 'Free-form creative brainstorming',
    category: 'general',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '头脑风暴主题' : 'Brainstorm Topic')
      root.children = [
        createNode(lang === 'zh' ? '核心问题' : 'Core Problem'),
        createNode(lang === 'zh' ? '目标用户' : 'Target Users'),
        createNode(lang === 'zh' ? '关键资源' : 'Key Resources'),
        createNode(lang === 'zh' ? '潜在风险' : 'Potential Risks'),
        createNode(lang === 'zh' ? '创新方向' : 'Innovation Directions'),
      ]
      return root
    },
  },
  {
    id: 'swot',
    name: 'SWOT 分析',
    nameEn: 'SWOT Analysis',
    icon: '📊',
    description: '优势、劣势、机会、威胁',
    descriptionEn: 'Strengths, Weaknesses, Opportunities, Threats',
    category: 'general',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? 'SWOT 分析' : 'SWOT Analysis')
      root.children = [
        createNode(lang === 'zh' ? '优势 (S)' : 'Strengths (S)', [
          createNode(lang === 'zh' ? '核心竞争力' : 'Core Strength'),
          createNode(lang === 'zh' ? '独特资源' : 'Unique Resources'),
        ]),
        createNode(lang === 'zh' ? '劣势 (W)' : 'Weaknesses (W)', [
          createNode(lang === 'zh' ? '关键短板' : 'Key Weakness'),
          createNode(lang === 'zh' ? '资源不足' : 'Resource Gaps'),
        ]),
        createNode(lang === 'zh' ? '机会 (O)' : 'Opportunities (O)', [
          createNode(lang === 'zh' ? '市场趋势' : 'Market Trends'),
          createNode(lang === 'zh' ? '技术突破' : 'Tech Breakthroughs'),
        ]),
        createNode(lang === 'zh' ? '威胁 (T)' : 'Threats (T)', [
          createNode(lang === 'zh' ? '竞争压力' : 'Competition'),
          createNode(lang === 'zh' ? '政策变化' : 'Regulation Changes'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'project',
    name: '项目规划',
    nameEn: 'Project Planning',
    icon: '📋',
    description: '目标、里程碑、资源分配',
    descriptionEn: 'Goals, milestones, resource allocation',
    category: 'general',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '项目名称' : 'Project Name')
      root.children = [
        createNode(lang === 'zh' ? '目标与愿景' : 'Goals & Vision'),
        createNode(lang === 'zh' ? '里程碑' : 'Milestones', [
          createNode(lang === 'zh' ? '阶段一' : 'Phase 1'),
          createNode(lang === 'zh' ? '阶段二' : 'Phase 2'),
          createNode(lang === 'zh' ? '阶段三' : 'Phase 3'),
        ]),
        createNode(lang === 'zh' ? '团队与资源' : 'Team & Resources'),
        createNode(lang === 'zh' ? '风险评估' : 'Risk Assessment'),
        createNode(lang === 'zh' ? '时间线' : 'Timeline'),
      ]
      return root
    },
  },
  {
    id: 'reading',
    name: '读书笔记',
    nameEn: 'Reading Notes',
    icon: '📚',
    description: '章节摘要与思考',
    descriptionEn: 'Chapter summaries and reflections',
    category: 'general',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '书名' : 'Book Title')
      root.children = [
        createNode(lang === 'zh' ? '核心观点' : 'Key Ideas'),
        createNode(lang === 'zh' ? '精彩摘录' : 'Highlights'),
        createNode(lang === 'zh' ? '个人思考' : 'Reflections'),
        createNode(lang === 'zh' ? '行动计划' : 'Action Items'),
      ]
      return root
    },
  },
  {
    id: 'decision',
    name: '决策分析',
    nameEn: 'Decision Matrix',
    icon: '⚖️',
    description: '多方案对比与决策',
    descriptionEn: 'Compare options and make decisions',
    category: 'general',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '决策主题' : 'Decision Topic')
      root.children = [
        createNode(lang === 'zh' ? '方案 A' : 'Option A'),
        createNode(lang === 'zh' ? '方案 B' : 'Option B'),
        createNode(lang === 'zh' ? '方案 C' : 'Option C'),
        createNode(lang === 'zh' ? '评估标准' : 'Evaluation Criteria', [
          createNode(lang === 'zh' ? '成本' : 'Cost'),
          createNode(lang === 'zh' ? '可行性' : 'Feasibility'),
          createNode(lang === 'zh' ? '影响力' : 'Impact'),
        ]),
      ]
      return root
    },
  },
  // === Brain Science Templates ===
  {
    id: 'brain-daily',
    name: '每日脑力规划',
    nameEn: 'Daily Brain Plan',
    icon: '🧠',
    description: '基于昼夜节律的高效日程安排',
    descriptionEn: 'Circadian rhythm-based high-efficiency daily schedule',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '今日脑力规划' : 'Today\'s Brain Plan')
      root.children = [
        createNode(lang === 'zh' ? '🌅 早晨高峰 (9-12)' : '🌅 Morning Peak (9-12)', [
          createNode(lang === 'zh' ? '深度工作/创造性任务' : 'Deep work / creative tasks'),
          createNode(lang === 'zh' ? '重要决策（前额叶最佳）' : 'Key decisions (PFC at peak)'),
        ]),
        createNode(lang === 'zh' ? '☀️ 午间恢复 (12-14)' : '☀️ Midday Recovery (12-14)', [
          createNode(lang === 'zh' ? '午餐+散步（注意力恢复）' : 'Lunch + walk (attention restoration)'),
          createNode(lang === 'zh' ? '20分钟午睡（记忆巩固）' : '20-min nap (memory consolidation)'),
        ]),
        createNode(lang === 'zh' ? '🌤️ 下午执行 (14-17)' : '🌤️ Afternoon Execution (14-17)', [
          createNode(lang === 'zh' ? '会议和协作（社交脑活跃）' : 'Meetings & collaboration (social brain active)'),
          createNode(lang === 'zh' ? '常规任务处理' : 'Routine task processing'),
        ]),
        createNode(lang === 'zh' ? '🌙 晚间充电 (17-22)' : '🌙 Evening Recharge (17-22)', [
          createNode(lang === 'zh' ? '轻度学习（间隔重复）' : 'Light learning (spaced repetition)'),
          createNode(lang === 'zh' ? '放松+远离屏幕（睡眠卫生）' : 'Relax + screen-free (sleep hygiene)'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'focus-session',
    name: '专注力训练',
    nameEn: 'Focus Session',
    icon: '🎯',
    description: '深度工作会话规划',
    descriptionEn: 'Deep work session planning',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '专注力训练会话' : 'Focus Training Session')
      root.children = [
        createNode(lang === 'zh' ? '📋 会前准备' : '📋 Pre-Session Prep', [
          createNode(lang === 'zh' ? '明确本次深度工作的具体目标' : 'Define specific deep work goal'),
          createNode(lang === 'zh' ? '消除干扰源（关闭通知）' : 'Eliminate distractions (disable notifications)'),
          createNode(lang === 'zh' ? '准备所需材料和资源' : 'Prepare materials and resources'),
        ]),
        createNode(lang === 'zh' ? '🌊 进入心流' : '🌊 Enter Flow', [
          createNode(lang === 'zh' ? '难度设定：比当前能力高4%' : 'Difficulty: 4% above current ability'),
          createNode(lang === 'zh' ? '90分钟不被打断的时间块' : '90-min uninterrupted time block'),
          createNode(lang === 'zh' ? '1分钟正念呼吸启动' : '1-min mindful breathing to start'),
        ]),
        createNode(lang === 'zh' ? '⏸️ 恢复间隙' : '⏸️ Recovery Break', [
          createNode(lang === 'zh' ? '5分钟身体活动' : '5-min physical movement'),
          createNode(lang === 'zh' ? '观看窗外绿色（注意力恢复）' : 'View greenery (attention restoration)'),
        ]),
        createNode(lang === 'zh' ? '✅ 会后复盘' : '✅ Post-Session Review', [
          createNode(lang === 'zh' ? '记录完成的内容' : 'Log completed work'),
          createNode(lang === 'zh' ? '评估专注质量 (1-10)' : 'Rate focus quality (1-10)'),
          createNode(lang === 'zh' ? '识别干扰因素和改进点' : 'Identify distractors and improvements'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'decision-brain',
    name: '脑科学决策',
    nameEn: 'Brain-Based Decision',
    icon: '⚡',
    description: '基于双系统理论的决策分析',
    descriptionEn: 'Dual-process theory based decision analysis',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '脑科学决策分析' : 'Brain-Based Decision Analysis')
      root.children = [
        createNode(lang === 'zh' ? '🔍 系统1检查' : '🔍 System 1 Check', [
          createNode(lang === 'zh' ? '我的第一直觉是什么？' : 'What\'s my gut reaction?'),
          createNode(lang === 'zh' ? '是否受情绪驱动？' : 'Is it emotion-driven?'),
          createNode(lang === 'zh' ? '当前认知状态如何？（疲劳？压力？）' : 'Current cognitive state? (fatigued? stressed?)'),
        ]),
        createNode(lang === 'zh' ? '🧠 认知偏差扫描' : '🧠 Bias Scan', [
          createNode(lang === 'zh' ? '确认偏差：我是否只看支持自己的证据？' : 'Confirmation: Only seeing supporting evidence?'),
          createNode(lang === 'zh' ? '锚定效应：是否被某个数字固定？' : 'Anchoring: Fixed on a number?'),
          createNode(lang === 'zh' ? '沉没成本：是否因已投入而不愿放弃？' : 'Sunk cost: Unwilling to quit due to past investment?'),
          createNode(lang === 'zh' ? '损失厌恶：是否因害怕损失而不敢行动？' : 'Loss aversion: Afraid to act due to fear of loss?'),
        ]),
        createNode(lang === 'zh' ? '📊 系统2分析' : '📊 System 2 Analysis', [
          createNode(lang === 'zh' ? '列出所有选项的利弊' : 'List pros/cons of all options'),
          createNode(lang === 'zh' ? '寻找反对自己偏好的证据' : 'Seek evidence against your preference'),
          createNode(lang === 'zh' ? '10/10/10法则：10分钟/10个月/10年后怎么看？' : '10/10/10 rule: How will I feel in 10 min/months/years?'),
        ]),
        createNode(lang === 'zh' ? '⚡ 执行决策' : '⚡ Execute Decision', [
          createNode(lang === 'zh' ? '设定明确的行动步骤' : 'Set clear action steps'),
          createNode(lang === 'zh' ? '建立复盘检查点' : 'Build review checkpoints'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'stress-audit',
    name: '压力审计',
    nameEn: 'Stress Audit',
    icon: '🌊',
    description: '压力源识别与科学应对策略',
    descriptionEn: 'Stress source identification and scientific coping strategies',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '个人压力审计' : 'Personal Stress Audit')
      root.children = [
        createNode(lang === 'zh' ? '📋 压力源盘点' : '📋 Stress Source Inventory', [
          createNode(lang === 'zh' ? '工作相关（工作量/截止日/角色模糊）' : 'Work-related (load/deadlines/role ambiguity)'),
          createNode(lang === 'zh' ? '人际相关（冲突/期望/沟通）' : 'Interpersonal (conflict/expectations/communication)'),
          createNode(lang === 'zh' ? '个人相关（健康/财务/家庭）' : 'Personal (health/finances/family)'),
        ]),
        createNode(lang === 'zh' ? '🚨 压力信号检测' : '🚨 Stress Signal Detection', [
          createNode(lang === 'zh' ? '身体信号（头痛/失眠/食欲变化）' : 'Physical (headaches/insomnia/appetite changes)'),
          createNode(lang === 'zh' ? '情绪信号（焦虑/易怒/低落）' : 'Emotional (anxiety/irritability/low mood)'),
          createNode(lang === 'zh' ? '行为信号（拖延/社交退缩/暴饮暴食）' : 'Behavioral (procrastination/withdrawal/overeating)'),
        ]),
        createNode(lang === 'zh' ? '🛡️ 应对策略库' : '🛡️ Coping Strategy Toolkit', [
          createNode(lang === 'zh' ? '即时恢复：4-7-8呼吸法' : 'Instant: 4-7-8 breathing'),
          createNode(lang === 'zh' ? '认知重评：重新定义压力源' : 'Cognitive reappraisal: reframe stressors'),
          createNode(lang === 'zh' ? '身体释放：有氧运动' : 'Physical: aerobic exercise'),
          createNode(lang === 'zh' ? '社交支持：与信任的人交流' : 'Social: talk to trusted people'),
        ]),
        createNode(lang === 'zh' ? '🔄 预防措施' : '🔄 Prevention Measures', [
          createNode(lang === 'zh' ? '建立工作边界' : 'Set work boundaries'),
          createNode(lang === 'zh' ? '规律睡眠和运动' : 'Regular sleep and exercise'),
          createNode(lang === 'zh' ? '正念日常练习' : 'Daily mindfulness practice'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'learning-plan',
    name: '科学学习计划',
    nameEn: 'Scientific Learning Plan',
    icon: '📖',
    description: '基于学习科学的高效学习规划',
    descriptionEn: 'Learning-science-based efficient study planning',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '科学学习计划' : 'Scientific Learning Plan')
      root.children = [
        createNode(lang === 'zh' ? '🎯 学习目标' : '🎯 Learning Goals', [
          createNode(lang === 'zh' ? '明确具体的可测量目标' : 'Define specific, measurable goals'),
          createNode(lang === 'zh' ? '拆分知识块和技能点' : 'Break into knowledge chunks and skills'),
        ]),
        createNode(lang === 'zh' ? '📅 间隔重复计划' : '📅 Spaced Repetition Plan', [
          createNode(lang === 'zh' ? '第1天：初始学习' : 'Day 1: Initial learning'),
          createNode(lang === 'zh' ? '第2天：首次复习' : 'Day 2: First review'),
          createNode(lang === 'zh' ? '第4天：二次复习' : 'Day 4: Second review'),
          createNode(lang === 'zh' ? '第7天：三次复习' : 'Day 7: Third review'),
          createNode(lang === 'zh' ? '第30天：长期巩固' : 'Day 30: Long-term consolidation'),
        ]),
        createNode(lang === 'zh' ? '🧪 主动测试' : '🧪 Active Testing', [
          createNode(lang === 'zh' ? '闭卷回忆练习' : 'Closed-book recall exercises'),
          createNode(lang === 'zh' ? '教别人（最强提取练习）' : 'Teach others (strongest retrieval practice)'),
        ]),
        createNode(lang === 'zh' ? '🔀 交错练习' : '🔀 Interleaved Practice', [
          createNode(lang === 'zh' ? '混合不同类型的练习' : 'Mix different types of exercises'),
          createNode(lang === 'zh' ? '在不同情境中应用知识' : 'Apply knowledge in varied contexts'),
        ]),
      ]
      return root
    },
  },
  {
    id: 'creativity-boost',
    name: '创造力激发',
    nameEn: 'Creativity Boost',
    icon: '💡',
    description: '基于脑科学的创意工作流',
    descriptionEn: 'Neuroscience-based creative workflow',
    category: 'brain',
    build: (lang) => {
      const root = createRootNode(lang === 'zh' ? '创造力激发工作流' : 'Creativity Boost Workflow')
      root.children = [
        createNode(lang === 'zh' ? '📥 准备阶段：积累素材' : '📥 Preparation: Gather Material', [
          createNode(lang === 'zh' ? '广泛收集相关领域信息' : 'Broadly collect relevant information'),
          createNode(lang === 'zh' ? '跨领域寻找灵感（远距离联想）' : 'Cross-domain inspiration (remote association)'),
          createNode(lang === 'zh' ? '记录所有想法不筛选' : 'Record all ideas without filtering'),
        ]),
        createNode(lang === 'zh' ? '🥚 孵化阶段：让潜意识工作' : '🥚 Incubation: Let Subconscious Work', [
          createNode(lang === 'zh' ? '散步/淋浴/简单家务（低认知负荷）' : 'Walk/shower/chores (low cognitive load)'),
          createNode(lang === 'zh' ? '远离问题让默认模式网络激活' : 'Step away to activate default mode network'),
          createNode(lang === 'zh' ? '睡前思考问题利用睡眠孵化' : 'Think before sleep for sleep incubation'),
        ]),
        createNode(lang === 'zh' ? '💡 顿悟阶段：捕捉灵感' : '💡 Illumination: Capture Insights', [
          createNode(lang === 'zh' ? '随时记录冒出的想法' : 'Record all emerging ideas immediately'),
          createNode(lang === 'zh' ? '不要在此阶段评估' : 'Do not evaluate at this stage'),
        ]),
        createNode(lang === 'zh' ? '✅ 验证阶段：精炼筛选' : '✅ Verification: Refine & Select', [
          createNode(lang === 'zh' ? '评估可行性和创新性' : 'Evaluate feasibility and innovation'),
          createNode(lang === 'zh' ? '原型化和快速测试' : 'Prototype and quick test'),
        ]),
      ]
      return root
    },
  },
]

export function getTemplates(): Template[] {
  return templates
}

export function getTemplateById(id: string): Template | undefined {
  return templates.find(t => t.id === id)
}

export function applyTemplate(id: string, lang: 'zh' | 'en'): MindMapNode | null {
  const template = getTemplateById(id)
  if (!template) return null
  return template.build(lang)
}

export function useTemplates() {
  const templatesList = getTemplates()
  const apply = useCallback(
    (id: string, lang: 'zh' | 'en') => applyTemplate(id, lang),
    [],
  )
  return { templates: templatesList, apply }
}
