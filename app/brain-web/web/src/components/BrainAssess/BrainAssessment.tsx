import { useState, useCallback, useEffect, useRef } from 'react'
import { RotateCcw, ArrowLeft, Brain, Zap, Eye } from 'lucide-react'
import { useMindMapStore } from '@/store/mindmapStore'

const t = (zh: string, en: string, lang: 'zh' | 'en') => (lang === 'zh' ? zh : en)

type TestType = 'select' | 'schulte' | 'reaction'
type GameState = 'idle' | 'playing' | 'result'

function shuffleArray<T>(arr: T[]): T[] {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

export function BrainAssessment() {
  const language = useMindMapStore((s) => s.settings.language)
  const addAssessment = useMindMapStore((s) => s.addAssessment)
  const assessments = useMindMapStore((s) => s.assessments)

  const [testType, setTestType] = useState<TestType>('select')
  const [gameState, setGameState] = useState<GameState>('idle')
  const [score, setScore] = useState(0)

  // Schulte grid state
  const [schulteNumbers, setSchulteNumbers] = useState<number[]>([])
  const [schulteNext, setSchulteNext] = useState(1)
  const [schulteTime, setSchulteTime] = useState(0)
  const schulteTimerRef = useRef<ReturnType<typeof setInterval> | null>(null)
  const schulteStartRef = useRef(0)

  // Reaction time state
  const [reactionState, setReactionState] = useState<'waiting' | 'ready' | 'click' | 'too-early' | 'done'>('waiting')
  const [reactionAttempts, setReactionAttempts] = useState<number[]>([])
  const reactionTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null)
  const reactionStartRef = useRef(0)

  const startSchulte = useCallback(() => {
    setSchulteNumbers(shuffleArray(Array.from({ length: 25 }, (_, i) => i + 1)))
    setSchulteNext(1)
    setSchulteTime(0)
    setGameState('playing')
    schulteStartRef.current = Date.now()
    schulteTimerRef.current = setInterval(() => {
      setSchulteTime(Math.floor((Date.now() - schulteStartRef.current) / 100) / 10)
    }, 100)
  }, [])

  const handleSchulteClick = useCallback((num: number) => {
    if (num === schulteNext) {
      if (schulteNext === 25) {
        if (schulteTimerRef.current) clearInterval(schulteTimerRef.current)
        const finalTime = Math.floor((Date.now() - schulteStartRef.current) / 100) / 10
        setSchulteTime(finalTime)
        // Score: lower time = better (norm: ~25-40s for adults)
        const s = Math.max(0, Math.round(100 - (finalTime - 20) * 1.5))
        setScore(s)
        setGameState('result')
        addAssessment({
          id: Date.now().toString(),
          type: 'attention',
          score: s,
          date: new Date().toISOString(),
          details: { time: finalTime },
        })
      } else {
        setSchulteNext(schulteNext + 1)
      }
    }
  }, [schulteNext, addAssessment])

  const startReaction = useCallback(() => {
    setReactionAttempts([])
    setGameState('playing')
    setReactionState('waiting')
    // Schedule first round
    const delay = 1000 + Math.random() * 3000
    reactionTimerRef.current = setTimeout(() => setReactionState('ready'), delay)
  }, [])

  const handleReactionClick = useCallback(() => {
    if (reactionState === 'waiting') {
      setReactionState('too-early')
      if (reactionTimerRef.current) clearTimeout(reactionTimerRef.current)
    } else if (reactionState === 'ready') {
      const rt = Date.now() - reactionStartRef.current
      const newAttempts = [...reactionAttempts, rt]
      setReactionAttempts(newAttempts)

      if (newAttempts.length >= 5) {
        // Completed
        const avg = Math.round(newAttempts.reduce((a, b) => a + b, 0) / newAttempts.length)
        // Score: lower = better (norm: ~250ms for adults)
        const s = Math.max(0, Math.round(100 - (avg - 150) * 0.2))
        setScore(s)
        setGameState('result')
        setReactionState('done')
        addAssessment({
          id: Date.now().toString(),
          type: 'processing',
          score: s,
          date: new Date().toISOString(),
          details: { avgReactionMs: avg },
        })
      } else {
        // Next round
        setReactionState('waiting')
        const delay = 1000 + Math.random() * 3000
        reactionTimerRef.current = setTimeout(() => setReactionState('ready'), delay)
      }
    } else if (reactionState === 'too-early') {
      // Restart
      setReactionState('waiting')
      const delay = 1000 + Math.random() * 3000
      reactionTimerRef.current = setTimeout(() => setReactionState('ready'), delay)
    }
  }, [reactionState, reactionAttempts, addAssessment])

  useEffect(() => {
    if (reactionState === 'ready') {
      reactionStartRef.current = Date.now()
    }
  }, [reactionState])

  useEffect(() => {
    return () => {
      if (schulteTimerRef.current) clearInterval(schulteTimerRef.current)
      if (reactionTimerRef.current) clearTimeout(reactionTimerRef.current)
    }
  }, [])

  const resetTest = useCallback(() => {
    if (schulteTimerRef.current) clearInterval(schulteTimerRef.current)
    if (reactionTimerRef.current) clearTimeout(reactionTimerRef.current)
    setGameState('idle')
    setScore(0)
  }, [])

  if (testType === 'select') {
    return (
      <div className="flex flex-col items-center justify-center h-full px-4 py-8">
        <h2 className="text-xl font-bold text-gray-900 dark:text-gray-100 mb-2">
          {t('脑力测评', 'Brain Assessment', language)}
        </h2>
        <p className="text-sm text-gray-500 dark:text-gray-400 mb-8 text-center max-w-sm">
          {t('通过科学测试评估你的注意力、反应速度等认知能力', 'Evaluate your attention, reaction speed and cognitive abilities', language)}
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 w-full max-w-lg">
          <button
            onClick={() => setTestType('schulte')}
            className="p-6 bg-white dark:bg-gray-800/50 border border-gray-200 dark:border-gray-700 rounded-2xl hover:border-indigo-300 dark:hover:border-indigo-500/30 hover:shadow-lg transition-all text-left group"
          >
            <div className="flex items-center gap-3 mb-3">
              <div className="w-10 h-10 flex items-center justify-center bg-emerald-100 dark:bg-emerald-500/20 rounded-xl">
                <Eye size={20} className="text-emerald-600 dark:text-emerald-400" />
              </div>
              <h3 className="font-semibold text-gray-800 dark:text-gray-200 group-hover:text-indigo-600 dark:group-hover:text-indigo-400">
                {t('舒尔特方格', 'Schulte Grid', language)}
              </h3>
            </div>
            <p className="text-xs text-gray-500 dark:text-gray-500 leading-relaxed">
              {t('测试注意力分配和视觉搜索速度', 'Test attention distribution and visual search speed', language)}
            </p>
          </button>

          <button
            onClick={() => { setTestType('reaction'); startReaction() }}
            className="p-6 bg-white dark:bg-gray-800/50 border border-gray-200 dark:border-gray-700 rounded-2xl hover:border-indigo-300 dark:hover:border-indigo-500/30 hover:shadow-lg transition-all text-left group"
          >
            <div className="flex items-center gap-3 mb-3">
              <div className="w-10 h-10 flex items-center justify-center bg-amber-100 dark:bg-amber-500/20 rounded-xl">
                <Zap size={20} className="text-amber-600 dark:text-amber-400" />
              </div>
              <h3 className="font-semibold text-gray-800 dark:text-gray-200 group-hover:text-indigo-600 dark:group-hover:text-indigo-400">
                {t('反应时间', 'Reaction Time', language)}
              </h3>
            </div>
            <p className="text-xs text-gray-500 dark:text-gray-500 leading-relaxed">
              {t('测量处理速度和警觉水平', 'Measure processing speed and alertness', language)}
            </p>
          </button>
        </div>

        {/* Recent results */}
        {assessments.length > 0 && (
          <div className="mt-8 w-full max-w-lg">
            <h3 className="text-sm font-semibold text-gray-600 dark:text-gray-400 mb-3">
              {t('最近记录', 'Recent Results', language)}
            </h3>
            <div className="space-y-2">
              {assessments.slice(-5).reverse().map(a => (
                <div key={a.id} className="flex items-center justify-between p-3 bg-gray-50 dark:bg-gray-800/30 rounded-xl">
                  <div className="flex items-center gap-2">
                    <Brain size={14} className="text-indigo-500" />
                    <span className="text-xs text-gray-600 dark:text-gray-400">
                      {a.type === 'attention' ? t('舒尔特方格', 'Schulte Grid', language) : t('反应时间', 'Reaction Time', language)}
                    </span>
                  </div>
                  <div className="text-right">
                    <span className="text-sm font-bold text-gray-800 dark:text-gray-200">{a.score}</span>
                    <span className="text-[10px] text-gray-400 ml-1">{new Date(a.date).toLocaleDateString()}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    )
  }

  // Schulte Grid
  if (testType === 'schulte') {
    return (
      <div className="flex flex-col items-center justify-center h-full px-4 py-6">
        <button onClick={() => { resetTest(); setTestType('select') }} className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700 dark:hover:text-gray-300 mb-4">
          <ArrowLeft size={14} />
          {t('返回', 'Back', language)}
        </button>

        {gameState === 'idle' && (
          <div className="text-center">
            <h3 className="text-lg font-bold text-gray-800 dark:text-gray-200 mb-3">
              {t('舒尔特方格测试', 'Schulte Grid Test', language)}
            </h3>
            <p className="text-sm text-gray-500 dark:text-gray-400 mb-6 max-w-sm">
              {t('尽快按顺序点击 1-25 的数字。测试你的注意力分配和视觉搜索速度。', 'Click numbers 1-25 in order as fast as possible. Tests attention distribution and visual search speed.', language)}
            </p>
            <button onClick={startSchulte} className="px-6 py-3 bg-indigo-500 hover:bg-indigo-600 text-white font-medium rounded-xl transition-colors">
              {t('开始测试', 'Start Test', language)}
            </button>
          </div>
        )}

        {gameState === 'playing' && (
          <>
            <div className="text-center mb-4">
              <span className="text-xs text-gray-500">{t('点击数字:', 'Next:', language)}</span>
              <span className="ml-2 text-2xl font-bold text-indigo-500">{schulteNext}</span>
              <span className="ml-4 text-sm text-gray-400 font-mono">{schulteTime}s</span>
            </div>
            <div className="grid grid-cols-5 gap-1.5 w-64 h-64 sm:w-72 sm:h-72">
              {schulteNumbers.map((num) => (
                <button
                  key={num}
                  onClick={() => handleSchulteClick(num)}
                  className={`flex items-center justify-center text-lg font-bold rounded-lg transition-all select-none ${
                    num < schulteNext
                      ? 'bg-gray-100 dark:bg-gray-800 text-gray-300 dark:text-gray-700'
                      : 'bg-white dark:bg-gray-700 text-gray-800 dark:text-gray-200 hover:bg-indigo-50 dark:hover:bg-indigo-500/20 border border-gray-200 dark:border-gray-600 shadow-sm active:scale-95'
                  }`}
                >
                  {num}
                </button>
              ))}
            </div>
          </>
        )}

        {gameState === 'result' && (
          <div className="text-center">
            <div className="text-5xl mb-4">{score >= 80 ? '🏆' : score >= 50 ? '👍' : '💪'}</div>
            <h3 className="text-xl font-bold text-gray-800 dark:text-gray-200 mb-2">
              {t('测试完成!', 'Test Complete!', language)}
            </h3>
            <p className="text-sm text-gray-500 dark:text-gray-400 mb-2">
              {t('用时:', 'Time:', language)} <span className="font-bold text-indigo-500">{schulteTime}s</span>
            </p>
            <p className="text-sm text-gray-500 dark:text-gray-400 mb-1">
              {t('得分:', 'Score:', language)} <span className="font-bold text-indigo-500">{score}</span>/100
            </p>
            <p className="text-xs text-gray-400 dark:text-gray-600 mb-6 max-w-xs mx-auto">
              {score >= 80
                ? t('优秀！你的视觉注意力分配能力很强。', 'Excellent! Your visual attention distribution is strong.', language)
                : score >= 50
                  ? t('良好。继续训练可以提升注意力分配能力。', 'Good. Continued training can improve attention distribution.', language)
                  : t('通过舒尔特方格日常练习可以有效提升注意力。', 'Daily Schulte grid practice can effectively improve attention.', language)}
            </p>
            <div className="flex gap-3">
              <button onClick={startSchulte} className="px-4 py-2 bg-indigo-500 hover:bg-indigo-600 text-white text-sm rounded-xl transition-colors">
                <RotateCcw size={14} className="inline mr-1.5" />
                {t('重试', 'Retry', language)}
              </button>
              <button onClick={() => { resetTest(); setTestType('select') }} className="px-4 py-2 bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 text-sm rounded-xl hover:bg-gray-200 dark:hover:bg-gray-700 transition-colors">
                {t('返回', 'Back', language)}
              </button>
            </div>
          </div>
        )}
      </div>
    )
  }

  // Reaction Time
  return (
    <div className="flex flex-col items-center justify-center h-full px-4 py-6">
      <button onClick={() => { resetTest(); setTestType('select') }} className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700 dark:hover:text-gray-300 mb-4">
        <ArrowLeft size={14} />
        {t('返回', 'Back', language)}
      </button>

      {gameState === 'result' ? (
        <div className="text-center">
          <div className="text-5xl mb-4">{score >= 80 ? '⚡' : score >= 50 ? '👍' : '💪'}</div>
          <h3 className="text-xl font-bold text-gray-800 dark:text-gray-200 mb-2">
            {t('测试完成!', 'Test Complete!', language)}
          </h3>
          <p className="text-sm text-gray-500 dark:text-gray-400 mb-1">
            {t('平均反应时间:', 'Avg Reaction:', language)} <span className="font-bold text-indigo-500">{Math.round(reactionAttempts.reduce((a, b) => a + b, 0) / reactionAttempts.length)}ms</span>
          </p>
          <p className="text-sm text-gray-500 dark:text-gray-400 mb-1">
            {t('得分:', 'Score:', language)} <span className="font-bold text-indigo-500">{score}</span>/100
          </p>
          <p className="text-xs text-gray-400 dark:text-gray-600 mb-6 max-w-xs mx-auto">
            {t('成年人平均反应时间约 250ms。充足的睡眠和规律的有氧运动有助于提升反应速度。', 'Average adult reaction time is ~250ms. Adequate sleep and aerobic exercise help improve reaction speed.', language)}
          </p>
          <div className="flex gap-3">
            <button onClick={startReaction} className="px-4 py-2 bg-indigo-500 hover:bg-indigo-600 text-white text-sm rounded-xl transition-colors">
              <RotateCcw size={14} className="inline mr-1.5" />
              {t('重试', 'Retry', language)}
            </button>
            <button onClick={() => { resetTest(); setTestType('select') }} className="px-4 py-2 bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 text-sm rounded-xl hover:bg-gray-200 dark:hover:bg-gray-700 transition-colors">
              {t('返回', 'Back', language)}
            </button>
          </div>
        </div>
      ) : (
        <button
          onClick={handleReactionClick}
          className={`w-64 h-64 sm:w-72 sm:h-72 rounded-3xl flex flex-col items-center justify-center transition-all ${
            reactionState === 'ready'
              ? 'bg-emerald-500 hover:bg-emerald-600 text-white cursor-pointer'
              : reactionState === 'too-early'
                ? 'bg-red-500 text-white cursor-pointer'
                : 'bg-gray-200 dark:bg-gray-700 text-gray-500 dark:text-gray-400 cursor-wait'
          }`}
        >
          {reactionState === 'waiting' && (
            <>
              <Zap size={32} className="mb-2 opacity-50" />
              <p className="text-sm font-medium">{t('等待变绿...', 'Wait for green...', language)}</p>
              <p className="text-xs mt-1 opacity-70">
                {t('轮次', 'Round', language)} {reactionAttempts.length + 1}/5
              </p>
            </>
          )}
          {reactionState === 'ready' && (
            <>
              <Zap size={32} className="mb-2" />
              <p className="text-lg font-bold">{t('点击!', 'Click!', language)}</p>
            </>
          )}
          {reactionState === 'too-early' && (
            <>
              <p className="text-lg font-bold mb-1">{t('太早了!', 'Too early!', language)}</p>
              <p className="text-xs">{t('点击重试', 'Click to retry', language)}</p>
            </>
          )}
          {reactionAttempts.length > 0 && reactionState === 'waiting' && (
            <p className="text-xs mt-2 opacity-50">
              {t('上次:', 'Last:', language)} {reactionAttempts[reactionAttempts.length - 1]}ms
            </p>
          )}
        </button>
      )}
    </div>
  )
}
