export interface MindMapNode {
  id: string
  content: string
  children: MindMapNode[]
  payload?: {
    fold?: 0 | 1 | 2
    color?: string
    attachment?: {
      imageUrl?: string
      linkUrl?: string
      note?: string
    }
    [key: string]: unknown
  }
}

export interface LLMConfig {
  apiKey: string
  baseUrl: string
  model: string
}

export interface LLMMessage {
  role: 'system' | 'user' | 'assistant'
  content: string
}

export interface Settings {
  llm: LLMConfig
  theme: 'light' | 'dark'
  language: 'zh' | 'en'
  expandCount: number
  autoFit: boolean
  initialExpandLevel: number
  customSystemPrompt: string
  platformMode: PlatformMode
}

export interface HistoryEntry {
  root: MindMapNode
  selectedNodeId: string | null
  selectedNodeIds: string[]
}

export type AIAction = 'expand' | 'refine' | 'reorganize' | 'summarize' | 'brainstorm' | 'explain' | 'apply' | 'quiz'

export interface AIActionItem {
  key: AIAction
  label: string
  labelEn: string
  description: string
  descriptionEn: string
  icon: string
}

export interface NodePathItem {
  id: string
  content: string
  depth: number
}

export interface ContextMenuPosition {
  x: number
  y: number
}

export interface CustomAction {
  id: string
  name: string
  prompt: string
  icon: string
}

// === Brain Science Platform Types ===

export type BrainDomain =
  | 'fundamentals' | 'attention' | 'memory' | 'decision'
  | 'creativity' | 'emotion' | 'stress' | 'sleep'
  | 'learning' | 'collaboration' | 'pathology'

export interface BrainKnowledgeCard {
  id: string
  domain: BrainDomain
  title: string
  titleEn: string
  summary: string
  summaryEn: string
  detail: string
  detailEn: string
  references: string[]
  tips: string[]
  tipsEn: string[]
  relatedCards: string[]
  difficulty: 'beginner' | 'intermediate' | 'advanced'
  icon: string
}

export interface LearningPath {
  id: string
  name: string
  nameEn: string
  description: string
  descriptionEn: string
  icon: string
  cardIds: string[]
  estimatedMinutes: number
}

export interface FocusSession {
  id: string
  startTime: number
  duration: number
  type: 'pomodoro' | 'deepwork' | 'freestyle'
  completed: boolean
}

export interface BrainAssessment {
  id: string
  type: 'attention' | 'memory' | 'processing'
  score: number
  date: string
  details: Record<string, number>
}

export type PlatformMode = 'brainpedia' | 'mindmap' | 'focus' | 'assess'
