import { useState, useMemo } from 'react'
import { Search, X } from 'lucide-react'
import type { BrainDomain } from '@/types'
import { BRAIN_DOMAINS, brainKnowledgeCards, searchCards, getCardsByDomain } from '@/data/brainKnowledge'
import { KnowledgeCard } from './KnowledgeCard'
import { useMindMapStore } from '@/store/mindmapStore'

const t = (zh: string, en: string, lang: 'zh' | 'en') => (lang === 'zh' ? zh : en)

interface BrainPediaPanelProps {
  onClose: () => void
}

export function BrainPediaPanel({ onClose }: BrainPediaPanelProps) {
  const language = useMindMapStore((s) => s.settings.language)
  const [selectedDomain, setSelectedDomain] = useState<BrainDomain | 'all'>('all')
  const [searchQuery, setSearchQuery] = useState('')
  const [selectedCardId, setSelectedCardId] = useState<string | null>(null)

  const filteredCards = useMemo(() => {
    if (searchQuery.trim()) {
      return searchCards(searchQuery, language)
    }
    if (selectedDomain === 'all') {
      return brainKnowledgeCards
    }
    return getCardsByDomain(selectedDomain)
  }, [selectedDomain, searchQuery, language])

  const selectedCard = selectedCardId
    ? brainKnowledgeCards.find(c => c.id === selectedCardId) ?? null
    : null

  if (selectedCard) {
    return (
      <div className="h-full flex flex-col">
        <KnowledgeCard card={selectedCard} onBack={() => setSelectedCardId(null)} />
      </div>
    )
  }

  return (
    <div className="h-full flex flex-col">
      {/* Header */}
      <div className="flex items-center justify-between px-4 py-3 border-b border-gray-100 dark:border-gray-800">
        <h2 className="text-base font-bold bg-gradient-to-r from-indigo-500 to-purple-500 bg-clip-text text-transparent">
          {t('脑科学百科', 'BrainPedia', language)}
        </h2>
        <button
          onClick={onClose}
          className="p-1 text-gray-400 hover:text-gray-600 dark:hover:text-gray-300 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors"
          aria-label={t('关闭', 'Close', language)}
        >
          <X size={16} />
        </button>
      </div>

      {/* Search */}
      <div className="px-4 py-2">
        <div className="relative">
          <Search size={14} className="absolute left-2.5 top-1/2 -translate-y-1/2 text-gray-400" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder={t('搜索脑科学知识...', 'Search brain science...', language)}
            className="w-full pl-8 pr-3 py-2 text-sm bg-gray-50 dark:bg-gray-800/50 border border-gray-200 dark:border-gray-700 rounded-lg text-gray-700 dark:text-gray-300 placeholder-gray-400 focus:outline-none focus:ring-1 focus:ring-indigo-500/50 focus:border-indigo-500/50"
          />
        </div>
      </div>

      {/* Domain filter */}
      {!searchQuery && (
        <div className="px-4 pb-2">
          <div className="flex flex-wrap gap-1.5">
            <button
              onClick={() => setSelectedDomain('all')}
              className={`px-2.5 py-1 text-[11px] font-medium rounded-full transition-colors ${
                selectedDomain === 'all'
                  ? 'bg-indigo-500 text-white'
                  : 'bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 hover:bg-gray-200 dark:hover:bg-gray-700'
              }`}
            >
              {t('全部', 'All', language)}
            </button>
            {BRAIN_DOMAINS.map((domain) => (
              <button
                key={domain.id}
                onClick={() => setSelectedDomain(domain.id)}
                className={`px-2.5 py-1 text-[11px] font-medium rounded-full transition-colors ${
                  selectedDomain === domain.id
                    ? 'bg-indigo-500 text-white'
                    : 'bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 hover:bg-gray-200 dark:hover:bg-gray-700'
                }`}
              >
                {domain.icon} {language === 'zh' ? domain.name : domain.nameEn}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Cards list */}
      <div className="flex-1 overflow-y-auto px-4 pb-4">
        <div className="space-y-2">
          {filteredCards.length === 0 && (
            <div className="text-center py-8 text-sm text-gray-400">
              {t('没有找到相关内容', 'No results found', language)}
            </div>
          )}
          {filteredCards.map((card) => (
            <button
              key={card.id}
              onClick={() => setSelectedCardId(card.id)}
              className="w-full text-left p-3 bg-white dark:bg-gray-800/50 hover:bg-indigo-50 dark:hover:bg-indigo-500/10 border border-gray-100 dark:border-gray-700/50 hover:border-indigo-200 dark:hover:border-indigo-500/30 rounded-xl transition-all group"
            >
              <div className="flex items-start gap-2.5">
                <span className="text-xl shrink-0">{card.icon}</span>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <h3 className="text-sm font-semibold text-gray-800 dark:text-gray-200 group-hover:text-indigo-600 dark:group-hover:text-indigo-400 truncate">
                      {language === 'zh' ? card.title : card.titleEn}
                    </h3>
                  </div>
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-0.5 line-clamp-2">
                    {language === 'zh' ? card.summary : card.summaryEn}
                  </p>
                  <div className="flex items-center gap-2 mt-1.5">
                    <span className="text-[10px] text-gray-400 dark:text-gray-600">
                      {BRAIN_DOMAINS.find(d => d.id === card.domain)?.icon}{' '}
                      {language === 'zh'
                        ? BRAIN_DOMAINS.find(d => d.id === card.domain)?.name
                        : BRAIN_DOMAINS.find(d => d.id === card.domain)?.nameEn}
                    </span>
                  </div>
                </div>
              </div>
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
