import { useState, useEffect, useCallback, useRef, useMemo } from 'react'
import { Play, Pause, RotateCcw, Timer, Brain } from 'lucide-react'
import { useMindMapStore } from '@/store/mindmapStore'
import type { FocusSession } from '@/types'

const t = (zh: string, en: string, lang: 'zh' | 'en') => (lang === 'zh' ? zh : en)

const FOCUS_MODES = {
  pomodoro: { focus: 25, break: 5, label: { zh: '番茄工作法', en: 'Pomodoro' }, icon: '🍅' },
  deepwork: { focus: 90, break: 20, label: { zh: '深度工作', en: 'Deep Work' }, icon: '🧠' },
  freestyle: { focus: 45, break: 10, label: { zh: '自由模式', en: 'Freestyle' }, icon: '🎯' },
} as const

type FocusMode = keyof typeof FOCUS_MODES

const TIPS_ZH = [
  '前额叶皮层在上午精力最充沛——适合做重要决策',
  '90分钟的专注周期与人体的基础休息-活动周期一致',
  '多任务处理会降低40%的工作效率',
  '自然环境能有效恢复被消耗的注意力资源',
  '心流状态下学习效率提升5倍',
  '间隔重复比集中复习的记忆效果高出50-100%',
  '深呼吸（呼气>吸气）能在90秒内激活副交感神经',
  '大脑每次只能处理4±1个信息块',
]

const TIPS_EN = [
  'PFC is sharpest in the morning — schedule important decisions then',
  '90-min focus cycles align with the body\'s basic rest-activity cycle',
  'Multitasking reduces work efficiency by 40%',
  'Natural environments effectively restore depleted attention',
  'Flow state boosts learning efficiency by 5x',
  'Spaced repetition outperforms massed practice by 50-100%',
  'Deep breathing (exhale > inhale) activates parasympathetic system in 90 seconds',
  'The brain can only handle 4±1 information chunks at a time',
]

function formatTime(seconds: number): string {
  const m = Math.floor(seconds / 60)
  const s = seconds % 60
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
}

export function FocusTimer() {
  const language = useMindMapStore((s) => s.settings.language)
  const addFocusSession = useMindMapStore((s) => s.addFocusSession)
  const focusSessions = useMindMapStore((s) => s.focusSessions)

  const [mode, setMode] = useState<FocusMode>('pomodoro')
  const [customMinutes, setCustomMinutes] = useState(45)
  const [timeLeft, setTimeLeft] = useState(FOCUS_MODES.pomodoro.focus * 60)
  const [isRunning, setIsRunning] = useState(false)
  const [isBreak, setIsBreak] = useState(false)
  const [goal, setGoal] = useState('')
  const [currentTip, setCurrentTip] = useState(0)
  const sessionIdRef = useRef<string>('')
  const startTimeRef = useRef<number>(0)

  const completedToday = useMemo(() => {
    const today = new Date().toDateString()
    return focusSessions.filter(
      s => s.completed && new Date(s.startTime).toDateString() === today
    ).length
  }, [focusSessions])

  const focusDuration = mode === 'freestyle' ? customMinutes : FOCUS_MODES[mode].focus
  const breakDuration = FOCUS_MODES[mode].break
  const tips = language === 'zh' ? TIPS_ZH : TIPS_EN

  useEffect(() => {
    if (!isRunning) return
    const timer = setInterval(() => {
      setTimeLeft(prev => {
        if (prev <= 1) {
          clearInterval(timer)
          if (!isBreak) {
            // Focus session completed
            const session: FocusSession = {
              id: sessionIdRef.current || Date.now().toString(),
              startTime: startTimeRef.current,
              duration: focusDuration,
              type: mode,
              completed: true,
            }
            addFocusSession(session)
            setIsBreak(true)
            return breakDuration * 60
          } else {
            // Break completed
            setIsBreak(false)
            setIsRunning(false)
            return focusDuration * 60
          }
        }
        return prev - 1
      })
    }, 1000)
    return () => clearInterval(timer)
  }, [isRunning, isBreak, focusDuration, breakDuration, mode, addFocusSession])

  // Rotate tips every 30 seconds
  useEffect(() => {
    if (!isRunning || isBreak) return
    const tipTimer = setInterval(() => {
      setCurrentTip(prev => (prev + 1) % tips.length)
    }, 30000)
    return () => clearInterval(tipTimer)
  }, [isRunning, isBreak, tips.length])

  const handleStart = useCallback(() => {
    if (!isRunning) {
      sessionIdRef.current = Date.now().toString()
      startTimeRef.current = Date.now()
      setIsRunning(true)
    }
  }, [isRunning])

  const handlePause = useCallback(() => {
    setIsRunning(false)
  }, [])

  const handleReset = useCallback(() => {
    setIsRunning(false)
    setIsBreak(false)
    setTimeLeft(focusDuration * 60)
  }, [focusDuration])

  const handleModeChange = useCallback((newMode: FocusMode) => {
    setMode(newMode)
    setIsRunning(false)
    setIsBreak(false)
    const dur = newMode === 'freestyle' ? customMinutes : FOCUS_MODES[newMode].focus
    setTimeLeft(dur * 60)
  }, [customMinutes])

  const handleCustomChange = useCallback((mins: number) => {
    setCustomMinutes(mins)
    if (mode === 'freestyle') {
      setTimeLeft(mins * 60)
    }
  }, [mode])

  const progress = isBreak
    ? 1 - timeLeft / (breakDuration * 60)
    : 1 - timeLeft / (focusDuration * 60)

  // Today's stats
  const todayMinutes = focusSessions
    .filter(s => s.completed && new Date(s.startTime).toDateString() === new Date().toDateString())
    .reduce((sum, s) => sum + s.duration, 0)

  return (
    <div className="flex flex-col items-center justify-center h-full px-4 py-8">
      {/* Mode selector */}
      <div className="flex gap-2 mb-8">
        {(Object.entries(FOCUS_MODES) as [FocusMode, typeof FOCUS_MODES[FocusMode]][]).map(([key, config]) => (
          <button
            key={key}
            onClick={() => handleModeChange(key)}
            className={`px-4 py-2 text-sm rounded-xl transition-all ${
              mode === key
                ? 'bg-indigo-500 text-white shadow-lg shadow-indigo-500/25'
                : 'bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 hover:bg-gray-200 dark:hover:bg-gray-700'
            }`}
          >
            {config.icon} {language === 'zh' ? config.label.zh : config.label.en}
          </button>
        ))}
      </div>

      {/* Custom duration for freestyle */}
      {mode === 'freestyle' && (
        <div className="mb-6 flex items-center gap-2">
          <span className="text-xs text-gray-500">{t('时长(分钟):', 'Duration (min):', language)}</span>
          <input
            type="number"
            min={5}
            max={180}
            value={customMinutes}
            onChange={(e) => handleCustomChange(Number(e.target.value) || 45)}
            className="w-16 px-2 py-1 text-sm text-center bg-gray-100 dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg text-gray-700 dark:text-gray-300"
          />
        </div>
      )}

      {/* Timer display */}
      <div className="relative w-56 h-56 mb-8">
        <svg className="w-full h-full -rotate-90" viewBox="0 0 100 100">
          <circle cx="50" cy="50" r="45" fill="none" stroke="currentColor" strokeWidth="2" className="text-gray-200 dark:text-gray-800" />
          <circle
            cx="50" cy="50" r="45" fill="none"
            stroke={isBreak ? '#10b981' : '#6366f1'}
            strokeWidth="3"
            strokeLinecap="round"
            strokeDasharray={`${2 * Math.PI * 45}`}
            strokeDashoffset={`${2 * Math.PI * 45 * (1 - progress)}`}
            className="transition-all duration-1000"
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-4xl font-mono font-bold text-gray-800 dark:text-gray-200">
            {formatTime(timeLeft)}
          </span>
          <span className={`text-xs mt-1 font-medium ${isBreak ? 'text-emerald-500' : 'text-indigo-500'}`}>
            {isBreak
              ? t('休息时间', 'Break Time', language)
              : t('专注中', 'Focusing', language)}
          </span>
        </div>
      </div>

      {/* Controls */}
      <div className="flex items-center gap-3 mb-8">
        <button
          onClick={handleReset}
          className="p-3 text-gray-400 hover:text-gray-600 dark:hover:text-gray-300 bg-gray-100 dark:bg-gray-800 rounded-full transition-colors"
          aria-label="Reset"
        >
          <RotateCcw size={18} />
        </button>
        <button
          onClick={isRunning ? handlePause : handleStart}
          className={`p-5 rounded-full shadow-lg transition-all ${
            isRunning
              ? 'bg-amber-500 hover:bg-amber-600 shadow-amber-500/25'
              : 'bg-indigo-500 hover:bg-indigo-600 shadow-indigo-500/25'
          } text-white`}
          aria-label={isRunning ? 'Pause' : 'Start'}
        >
          {isRunning ? <Pause size={24} /> : <Play size={24} className="ml-0.5" />}
        </button>
        <div className="w-11" /> {/* Spacer for alignment */}
      </div>

      {/* Goal input */}
      {!isRunning && !isBreak && timeLeft === focusDuration * 60 && (
        <div className="mb-6 w-full max-w-xs">
          <input
            type="text"
            value={goal}
            onChange={(e) => setGoal(e.target.value)}
            placeholder={t('设定本次专注目标...', 'Set your focus goal...', language)}
            className="w-full px-3 py-2 text-sm text-center bg-gray-50 dark:bg-gray-800/50 border border-gray-200 dark:border-gray-700 rounded-lg text-gray-700 dark:text-gray-300 placeholder-gray-400 focus:outline-none focus:ring-1 focus:ring-indigo-500/50"
          />
        </div>
      )}

      {/* Brain science tip */}
      {isRunning && !isBreak && (
        <div className="max-w-sm mx-auto mb-6 p-3 bg-indigo-50 dark:bg-indigo-500/10 border border-indigo-100 dark:border-indigo-500/20 rounded-xl">
          <div className="flex items-start gap-2">
            <Brain size={14} className="text-indigo-500 shrink-0 mt-0.5" />
            <p className="text-xs text-indigo-700 dark:text-indigo-300 leading-relaxed">
              {tips[currentTip]}
            </p>
          </div>
        </div>
      )}

      {/* Today's stats */}
      <div className="flex gap-6 text-center">
        <div>
          <div className="flex items-center gap-1 text-xs text-gray-400 dark:text-gray-500">
            <Timer size={12} />
            {t('今日专注', 'Today', language)}
          </div>
          <div className="text-lg font-bold text-gray-800 dark:text-gray-200">
            {todayMinutes}<span className="text-xs font-normal text-gray-400 ml-0.5">{t('分钟', 'min', language)}</span>
          </div>
        </div>
        <div>
          <div className="text-xs text-gray-400 dark:text-gray-500">{t('完成次数', 'Sessions', language)}</div>
          <div className="text-lg font-bold text-gray-800 dark:text-gray-200">
            {completedToday}
          </div>
        </div>
      </div>
    </div>
  )
}
