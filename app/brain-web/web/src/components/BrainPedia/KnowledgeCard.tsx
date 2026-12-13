import { ArrowLeft, BookOpen, Brain, Sparkles } from 'lucide-react'
import type { BrainKnowledgeCard as CardType } from '@/types'
import { getCardById } from '@/data/brainKnowledge'
import { useMindMapStore } from '@/store/mindmapStore'
import { createNode, createRootNode } from '@/utils/treeUtils'

const t = (zh: string, en: string, lang: 'zh' | 'en') => (lang === 'zh' ? zh : en)

const DIFFICULTY_LABELS = {
  beginner: { zh: '入门', en: 'Beginner', color: 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/20 dark:text-emerald-400' },
  intermediate: { zh: '进阶', en: 'Intermediate', color: 'bg-amber-100 text-amber-700 dark:bg-amber-500/20 dark:text-amber-400' },
  advanced: { zh: '高级', en: 'Advanced', color: 'bg-rose-100 text-rose-700 dark:bg-rose-500/20 dark:text-rose-400' },
}

interface KnowledgeCardProps {
  card: CardType
  onBack: () => void
}

export function KnowledgeCard({ card, onBack }: KnowledgeCardProps) {
  const language = useMindMapStore((s) => s.settings.language)
  const loadMindmap = useMindMapStore((s) => s.loadMindmap)

  const diff = DIFFICULTY_LABELS[card.difficulty]

  const handleLoadToMindMap = () => {
    const root = createRootNode(language === 'zh' ? card.title : card.titleEn)
    const tips = language === 'zh' ? card.tips : card.tipsEn
    const tipsNode = createNode(language === 'zh' ? '实用建议' : 'Practical Tips')
    tipsNode.children = tips.map(tip => createNode(tip))
    root.children = [
      createNode(language === 'zh' ? card.summary : card.summaryEn),
      tipsNode,
      createNode(language === 'zh' ? '相关主题' : 'Related Topics', card.relatedCards.map(id => {
        const related = getCardById(id)
        return createNode(related ? (language === 'zh' ? related.title : related.titleEn) : id)
      })),
    ]
    loadMindmap(root)
  }

  return (
    <div className="flex flex-col h-full">
      <button
        onClick={onBack}
        className="flex items-center gap-1.5 px-3 py-2 text-sm text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 transition-colors"
      >
        <ArrowLeft size={14} />
        {t('返回列表', 'Back to list', language)}
      </button>

      <div className="flex-1 overflow-y-auto px-4 pb-6">
        <div className="flex items-center gap-2 mb-3">
          <span className="text-3xl">{card.icon}</span>
          <div>
            <h2 className="text-lg font-bold text-gray-900 dark:text-gray-100">
              {language === 'zh' ? card.title : card.titleEn}
            </h2>
            <span className={`inline-block px-2 py-0.5 text-[11px] font-medium rounded-full mt-1 ${diff.color}`}>
              {language === 'zh' ? diff.zh : diff.en}
            </span>
          </div>
        </div>

        <div className="bg-indigo-50 dark:bg-indigo-500/10 border border-indigo-100 dark:border-indigo-500/20 rounded-xl p-4 mb-4">
          <div className="flex items-center gap-1.5 mb-2">
            <Brain size={14} className="text-indigo-500" />
            <span className="text-xs font-semibold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">
              {t('核心要点', 'Key Points', language)}
            </span>
          </div>
          <p className="text-sm text-gray-700 dark:text-gray-300 leading-relaxed">
            {language === 'zh' ? card.summary : card.summaryEn}
          </p>
        </div>

        <div className="mb-4">
          <h3 className="flex items-center gap-1.5 text-sm font-semibold text-gray-800 dark:text-gray-200 mb-2">
            <BookOpen size={14} />
            {t('详细解读', 'Detailed Explanation', language)}
          </h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
            {language === 'zh' ? card.detail : card.detailEn}
          </p>
        </div>

        <div className="mb-4">
          <h3 className="flex items-center gap-1.5 text-sm font-semibold text-gray-800 dark:text-gray-200 mb-2">
            <Sparkles size={14} />
            {t('职场应用建议', 'Workplace Tips', language)}
          </h3>
          <ul className="space-y-2">
            {(language === 'zh' ? card.tips : card.tipsEn).map((tip, i) => (
              <li key={i} className="flex items-start gap-2 text-sm text-gray-600 dark:text-gray-400">
                <span className="shrink-0 w-5 h-5 flex items-center justify-center bg-indigo-100 dark:bg-indigo-500/20 text-indigo-600 dark:text-indigo-400 rounded-full text-[11px] font-bold mt-0.5">
                  {i + 1}
                </span>
                {tip}
              </li>
            ))}
          </ul>
        </div>

        {card.references.length > 0 && (
          <div className="mb-4">
            <h3 className="text-xs font-semibold text-gray-500 dark:text-gray-500 mb-1.5 uppercase tracking-wider">
              {t('科学依据', 'References', language)}
            </h3>
            <ul className="space-y-1">
              {card.references.map((ref, i) => (
                <li key={i} className="text-[11px] text-gray-400 dark:text-gray-600">
                  {ref}
                </li>
              ))}
            </ul>
          </div>
        )}

        {card.relatedCards.length > 0 && (
          <div className="mb-4">
            <h3 className="text-xs font-semibold text-gray-500 dark:text-gray-500 mb-1.5 uppercase tracking-wider">
              {t('关联知识', 'Related Topics', language)}
            </h3>
            <div className="flex flex-wrap gap-1.5">
              {card.relatedCards.map(id => {
                const related = getCardById(id)
                if (!related) return null
                return (
                  <span key={id} className="px-2 py-1 text-[11px] bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 rounded-lg">
                    {related.icon} {language === 'zh' ? related.title : related.titleEn}
                  </span>
                )
              })}
            </div>
          </div>
        )}

        <button
          onClick={handleLoadToMindMap}
          className="w-full mt-4 py-2.5 px-4 bg-indigo-500 hover:bg-indigo-600 text-white text-sm font-medium rounded-xl transition-colors"
        >
          {t('加载到脑图', 'Load to Mind Map', language)}
        </button>
      </div>
    </div>
  )
}
