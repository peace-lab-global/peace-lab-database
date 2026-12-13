import { Component, type ReactNode, useState, useCallback, useEffect } from 'react'
import { Brain, Map, Timer, Gauge, BookOpen } from 'lucide-react'
import { MindMapCanvas } from '@/components/MindMap/MindMapCanvas'
import { Toolbar } from '@/components/Toolbar/Toolbar'
import { NodeContextMenu } from '@/components/NodeActions/NodeContextMenu'
import { SettingsDialog } from '@/components/Settings/SettingsDialog'
import { SearchPanel } from '@/components/MindMap/SearchPanel'
import { SessionHistory } from '@/components/MindMap/SessionHistory'
import { TemplateGallery } from '@/components/MindMap/TemplateGallery'
import { BrainPediaPanel } from '@/components/BrainPedia/BrainPediaPanel'
import { FocusTimer } from '@/components/FocusTraining/FocusTimer'
import { BrainAssessment } from '@/components/BrainAssess/BrainAssessment'
import { useExport } from '@/components/Settings/useExport'
import { useKeyboardShortcuts } from '@/components/Toolbar/useKeyboardShortcuts'
import { useMindMapStore } from '@/store/mindmapStore'
import { MarkmapProvider } from '@/hooks/useMarkmap'
import { useMarkmapContext } from '@/hooks/markmapContext'
import { hasShareData, loadShareData } from '@/utils/share'
import type { PlatformMode } from '@/types'

const t = (zh: string, en: string, lang: 'zh' | 'en') => (lang === 'zh' ? zh : en)

class ErrorBoundary extends Component<{ children: ReactNode }, { hasError: boolean; error: Error | null }> {
  state = { hasError: false, error: null as Error | null }
  static getDerivedStateFromError(error: Error) {
    return { hasError: true, error }
  }
  render() {
    if (this.state.hasError) {
      return (
        <div className="w-screen h-screen flex items-center justify-center bg-white dark:bg-gray-950 p-8">
          <div className="max-w-md text-center space-y-4">
            <div className="text-4xl select-none">Oops</div>
            <h2 className="text-lg font-semibold text-gray-900 dark:text-gray-100">
              {this.state.error?.message || 'Something went wrong'}
            </h2>
            <button
              className="px-4 py-2 bg-indigo-500 text-white rounded-lg hover:bg-indigo-600 transition-colors"
              onClick={() => window.location.reload()}
            >
              Reload
            </button>
          </div>
        </div>
      )
    }
    return this.props.children
  }
}

const MODE_TABS: { mode: PlatformMode; icon: React.ComponentType<{ size?: number; className?: string }>; label: string; labelEn: string }[] = [
  { mode: 'brainpedia', icon: Brain, label: '脑科学百科', labelEn: 'BrainPedia' },
  { mode: 'mindmap', icon: Map, label: '思维导图', labelEn: 'Mind Map' },
  { mode: 'focus', icon: Timer, label: '专注训练', labelEn: 'Focus' },
  { mode: 'assess', icon: Gauge, label: '脑力测评', labelEn: 'Assessment' },
]

function AppContent() {
  const [settingsOpen, setSettingsOpen] = useState(false)
  const [searchOpen, setSearchOpen] = useState(false)
  const [sessionHistoryOpen, setSessionHistoryOpen] = useState(false)
  const [templateGalleryOpen, setTemplateGalleryOpen] = useState(false)
  const [brainPediaOpen, setBrainPediaOpen] = useState(true)
  const language = useMindMapStore((s) => s.settings.language)
  const error = useMindMapStore((s) => s.error)
  const clearError = useMindMapStore((s) => s.clearError)
  const loadFromLocalStorage = useMindMapStore((s) => s.loadFromLocalStorage)
  const loadCustomActions = useMindMapStore((s) => s.loadCustomActions)
  const loadFocusSessions = useMindMapStore((s) => s.loadFocusSessions)
  const loadAssessments = useMindMapStore((s) => s.loadAssessments)
  const loadMindmap = useMindMapStore((s) => s.loadMindmap)
  const platformMode = useMindMapStore((s) => s.platformMode)
  const setPlatformMode = useMindMapStore((s) => s.setPlatformMode)

  useKeyboardShortcuts()

  const { svgRef } = useMarkmapContext()
  const { exportMarkdown, exportPng, exportSvg } = useExport(svgRef)

  useEffect(() => {
    loadFromLocalStorage()
    loadCustomActions()
    loadFocusSessions()
    loadAssessments()
    if (hasShareData()) {
      const data = loadShareData()
      if (data) loadMindmap(data)
    }
  }, [loadFromLocalStorage, loadCustomActions, loadFocusSessions, loadAssessments, loadMindmap])

  useEffect(() => {
    const handler = () => setSearchOpen(true)
    window.addEventListener('braindb:open-search', handler)
    return () => window.removeEventListener('braindb:open-search', handler)
  }, [])

  const handleExport = useCallback(
    (format: 'markdown' | 'svg' | 'png') => {
      if (format === 'markdown') exportMarkdown()
      else if (format === 'png') exportPng()
      else if (format === 'svg') exportSvg()
    },
    [exportMarkdown, exportPng, exportSvg],
  )

  return (
    <div className="w-screen h-screen overflow-hidden bg-white dark:bg-gray-950 text-gray-900 dark:text-gray-100 flex flex-col">
      {/* Mode tabs - top bar */}
      <div className="flex items-center justify-between px-3 py-1.5 bg-white/95 dark:bg-gray-900/95 border-b border-gray-100 dark:border-gray-800 backdrop-blur-md z-40">
        <div className="flex items-center gap-1">
          <h1 className="text-sm font-bold bg-gradient-to-r from-indigo-500 to-purple-500 bg-clip-text text-transparent mr-3 select-none">
            Brain DB
          </h1>
          {MODE_TABS.map(({ mode, icon: Icon, label, labelEn }) => (
            <button
              key={mode}
              onClick={() => setPlatformMode(mode)}
              className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg transition-all ${
                platformMode === mode
                  ? 'bg-indigo-500 text-white shadow-sm shadow-indigo-500/25'
                  : 'text-gray-500 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-800 hover:text-gray-700 dark:hover:text-gray-300'
              }`}
            >
              <Icon size={14} />
              <span className="hidden sm:inline">{t(label, labelEn, language)}</span>
            </button>
          ))}
        </div>
        {platformMode === 'brainpedia' && (
          <button
            onClick={() => setBrainPediaOpen(!brainPediaOpen)}
            className={`flex items-center gap-1 px-2.5 py-1.5 text-xs font-medium rounded-lg transition-colors ${
              brainPediaOpen
                ? 'bg-indigo-100 dark:bg-indigo-500/20 text-indigo-600 dark:text-indigo-400'
                : 'text-gray-500 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-800'
            }`}
          >
            <BookOpen size={13} />
            <span className="hidden sm:inline">{t('百科面板', 'Pedia Panel', language)}</span>
          </button>
        )}
      </div>

      {/* Main content area */}
      <div className="flex-1 relative overflow-hidden">
        {/* BrainPedia mode */}
        {platformMode === 'brainpedia' && (
          <div className="flex h-full">
            {brainPediaOpen && (
              <div className="w-80 lg:w-96 shrink-0 border-r border-gray-100 dark:border-gray-800 bg-white dark:bg-gray-950 overflow-hidden">
                <BrainPediaPanel onClose={() => setBrainPediaOpen(false)} />
              </div>
            )}
            <div className="flex-1 relative">
              <Toolbar
                onOpenSettings={() => setSettingsOpen(true)}
                onOpenSearch={() => setSearchOpen(true)}
                onOpenSessionHistory={() => setSessionHistoryOpen(true)}
                onOpenTemplateGallery={() => setTemplateGalleryOpen(true)}
                onExport={handleExport}
              />
              <MindMapCanvas />
              <NodeContextMenu />
            </div>
          </div>
        )}

        {/* Mind Map mode */}
        {platformMode === 'mindmap' && (
          <>
            <Toolbar
              onOpenSettings={() => setSettingsOpen(true)}
              onOpenSearch={() => setSearchOpen(true)}
              onOpenSessionHistory={() => setSessionHistoryOpen(true)}
              onOpenTemplateGallery={() => setTemplateGalleryOpen(true)}
              onExport={handleExport}
            />
            <MindMapCanvas />
            <NodeContextMenu />
          </>
        )}

        {/* Focus mode */}
        {platformMode === 'focus' && (
          <div className="h-full overflow-y-auto">
            <FocusTimer />
          </div>
        )}

        {/* Assessment mode */}
        {platformMode === 'assess' && (
          <div className="h-full overflow-y-auto">
            <BrainAssessment />
          </div>
        )}
      </div>

      {/* Dialogs */}
      <SettingsDialog open={settingsOpen} onClose={() => setSettingsOpen(false)} />
      <SearchPanel open={searchOpen} onClose={() => setSearchOpen(false)} />
      <SessionHistory open={sessionHistoryOpen} onClose={() => setSessionHistoryOpen(false)} />
      <TemplateGallery open={templateGalleryOpen} onClose={() => setTemplateGalleryOpen(false)} />

      {/* Error toast */}
      {error && (
        <div className="fixed bottom-6 left-1/2 -translate-x-1/2 z-50 flex items-center gap-3 px-4 py-3 bg-red-50 dark:bg-red-500/10 border border-red-200 dark:border-red-500/30 text-red-700 dark:text-red-400 rounded-xl shadow-lg backdrop-blur-sm max-w-md">
          <span className="text-sm flex-1">{error}</span>
          <button
            onClick={clearError}
            className="text-red-500 hover:text-red-700 dark:hover:text-red-300 text-sm font-medium"
          >
            {language === 'zh' ? '关闭' : 'Dismiss'}
          </button>
        </div>
      )}

      {/* Help hints - only in mindmap modes */}
      {(platformMode === 'mindmap' || platformMode === 'brainpedia') && (
        <>
          <div className="hidden sm:block absolute bottom-4 left-4 text-xs text-gray-300 dark:text-gray-700 select-none pointer-events-none z-10">
            {language === 'zh'
              ? '双击节点编辑 · 右键 AI 操作 · 滚轮缩放 · 拖拽平移 · 长按拖拽节点'
              : 'Double-click to edit · Right-click for AI · Scroll to zoom · Drag to pan · Long-press drag nodes'}
          </div>
          <div className="sm:hidden absolute bottom-4 left-4 text-xs text-gray-300 dark:text-gray-700 select-none pointer-events-none z-10">
            {language === 'zh'
              ? '双击编辑 · 长按拖拽 · 双指缩放'
              : 'Dbl-click edit · Long-press drag · Pinch zoom'}
          </div>
        </>
      )}
    </div>
  )
}

export default function App() {
  return (
    <ErrorBoundary>
      <MarkmapProvider>
        <AppContent />
      </MarkmapProvider>
    </ErrorBoundary>
  )
}

