/**
 * 语料库构建脚本
 * 从根目录各领域的 .md 文件（唯一内容真源）解析 frontmatter + 正文，生成：
 *   1. corpus/*.json —— JSON 索引
 *   2. web/src/data/brainKnowledge.ts —— 前端知识卡片数据（自动生成，勿手改）
 *
 * 运行: npx tsx scripts/build-corpus.ts
 * 校验失败（schema 不符）时以非零码退出。
 */

import { writeFileSync, readFileSync, readdirSync, existsSync, mkdirSync } from 'fs'
import { join, dirname, basename } from 'path'
import { fileURLToPath } from 'url'

const __dirname = dirname(fileURLToPath(import.meta.url))
const ROOT = join(__dirname, '..')
const CORPUS = join(ROOT, 'corpus')
const WEB_DATA = join(ROOT, 'web', 'src', 'data', 'brainKnowledge.ts')

// ---------- frontmatter / markdown parsing ----------

// Parse YAML-like frontmatter from .md file
function parseFrontmatter(content: string): Record<string, unknown> {
  const match = content.match(/^---\n([\s\S]*?)\n---/)
  if (!match) return {}
  const fm: Record<string, unknown> = {}
  const lines = match[1].split('\n')
  for (const line of lines) {
    const m = line.match(/^(\w+):\s*(.+)$/)
    if (!m) continue
    const key = m[1]
    let val: unknown = m[2].trim()
    // Parse arrays
    if (typeof val === 'string' && val.startsWith('[') && val.endsWith(']')) {
      val = val.slice(1, -1).split(',').map((s: string) => s.trim())
    }
    // Parse numbers
    if (typeof val === 'string' && /^\d+$/.test(val)) {
      val = parseInt(val, 10)
    }
    // Remove quotes
    if (typeof val === 'string' && val.startsWith('"') && val.endsWith('"')) {
      val = val.slice(1, -1)
    }
    fm[key] = val
  }
  return fm
}

// Some legacy .md files carry a second appended frontmatter block (the old card
// data). Only the FIRST document is the source of truth.
function firstDocument(content: string): string {
  const cut = content.search(/\n---\n(?=\w+:)/)
  return cut === -1 ? content : content.slice(0, cut)
}

function readMdFile(filepath: string): Record<string, unknown> {
  if (!existsSync(filepath)) return {}
  const content = readFileSync(filepath, 'utf-8')
  return parseFrontmatter(firstDocument(content))
}

interface ParsedCardBody {
  summary: string
  summaryEn: string
  detail: string
  detailEn: string
  references: string[]
  tips: string[]
  tipsEn: string[]
}

const TERMINAL_HEADING = /^##\s*(参考文献|References|职场建议|Practical Tips)/

// Join consecutive `> ` blockquote lines starting at index i; returns [text, nextIndex]
function readBlockquote(lines: string[], i: number): [string, number] {
  const parts: string[] = []
  while (i < lines.length && lines[i].startsWith('>')) {
    parts.push(lines[i].replace(/^>\s?/, ''))
    i++
  }
  return [parts.join(' ').trim(), i]
}

// Collect top-level `- ` bullets under a `## heading` section (indented
// continuation lines are appended to the previous bullet).
function readBullets(lines: string[], headingRe: RegExp): string[] {
  const items: string[] = []
  let inSection = false
  for (const line of lines) {
    if (/^##\s/.test(line)) {
      inSection = headingRe.test(line)
      continue
    }
    if (!inSection) continue
    const bullet = line.match(/^- (.*)$/)
    if (bullet) {
      items.push(bullet[1].trim())
    } else if (/^\s{2,}- /.test(line) && items.length) {
      items[items.length - 1] += ' ' + line.trim().replace(/^- /, '')
    }
  }
  return items
}

// Extract the web-facing card fields from the markdown body (after frontmatter).
function parseCardBody(body: string): ParsedCardBody {
  const lines = body.split('\n')

  // summary = first blockquote in the document
  let summary = ''
  let summaryEnd = -1
  for (let i = 0; i < lines.length; i++) {
    if (lines[i].startsWith('>')) {
      ;[summary, summaryEnd] = readBlockquote(lines, i)
      break
    }
  }
  // Fallback: first non-heading, non-empty paragraph
  if (!summary) {
    for (const line of lines) {
      const t = line.trim()
      if (t && !t.startsWith('#')) {
        summary = t
        break
      }
    }
  }

  // Locate the English half: an `---` hr followed (within 3 lines) by a blockquote
  let enQuoteIdx = -1
  for (let i = 0; i < lines.length; i++) {
    if (lines[i].trim() !== '---') continue
    for (let j = i + 1; j <= Math.min(i + 3, lines.length - 1); j++) {
      if (lines[j].startsWith('>')) {
        enQuoteIdx = j
        break
      }
      if (lines[j].trim()) break
    }
    if (enQuoteIdx !== -1 && enQuoteIdx > summaryEnd) break
    enQuoteIdx = -1
  }

  let summaryEn = ''
  let detailEn = ''
  if (enQuoteIdx !== -1) {
    let enEnd: number
    ;[summaryEn, enEnd] = readBlockquote(lines, enQuoteIdx)
    const enLines: string[] = []
    for (let i = enEnd; i < lines.length; i++) {
      if (TERMINAL_HEADING.test(lines[i])) break
      enLines.push(lines[i])
    }
    detailEn = enLines.join('\n').trim()
  }

  // Chinese detail: from after the summary quote to the En hr (or terminal heading)
  const zhLines: string[] = []
  for (let i = summaryEnd === -1 ? 0 : summaryEnd; i < lines.length; i++) {
    if (enQuoteIdx !== -1 && i < enQuoteIdx && lines[i].trim() === '---') {
      // hr that introduces the English half
      let isEnHr = false
      for (let j = i + 1; j <= Math.min(i + 3, enQuoteIdx); j++) {
        if (j === enQuoteIdx) isEnHr = true
      }
      if (isEnHr) break
    }
    if (TERMINAL_HEADING.test(lines[i])) break
    zhLines.push(lines[i])
  }
  const detail = zhLines.join('\n').trim()

  const references = readBullets(lines, /^##\s*(参考文献|.*References)/)
  const tips = readBullets(lines, /^##\s*职场建议/)
  const tipsEn = readBullets(lines, /^##\s*Practical Tips/)

  return {
    summary,
    summaryEn: summaryEn || summary,
    detail: detail || summary,
    detailEn: detailEn || detail,
    references,
    tips: tips.length ? tips : ['查看完整 .md 源文件获取详细实践建议'],
    tipsEn: tipsEn.length ? tipsEn : ['See full .md for detailed practical tips'],
  }
}

// ---------- schema ----------

const schema = JSON.parse(readFileSync(join(CORPUS, 'schema.json'), 'utf-8'))
const VALID_DOMAINS: string[] = schema.types.BrainDomain.enum
const REQUIRED_FIELDS: string[] = schema.types.BrainKnowledgeCard.required
const VALID_DIFFICULTY = ['beginner', 'intermediate', 'advanced']

const errors: string[] = []

function validateCard(card: Record<string, unknown>, source: string) {
  for (const field of REQUIRED_FIELDS) {
    if (!(field in card)) {
      errors.push(`${source}: 缺少必填字段 ${field}`)
      continue
    }
    const v = card[field]
    if (typeof v === 'string' && !v.trim()) {
      errors.push(`${source}: 字段 ${field} 为空字符串`)
    }
    if (Array.isArray(v) && v.some((x) => typeof x !== 'string')) {
      errors.push(`${source}: 字段 ${field} 含有非字符串元素`)
    }
  }
  if (typeof card.domain === 'string' && !VALID_DOMAINS.includes(card.domain)) {
    errors.push(`${source}: domain "${card.domain}" 不在 schema BrainDomain 枚举内`)
  }
  if (typeof card.difficulty === 'string' && !VALID_DIFFICULTY.includes(card.difficulty)) {
    errors.push(`${source}: difficulty "${card.difficulty}" 非法（须为 ${VALID_DIFFICULTY.join('/')}）`)
  }
}

// ---------- build ----------

// Domain directories
const DOMAIN_DIRS = [
  'fundamentals', 'attention', 'memory', 'decision', 'creativity',
  'emotion', 'stress', 'sleep', 'learning', 'collaboration', 'pathology'
]

console.log('\n📦 从 .md 文件构建 corpus JSON 索引与前端数据...\n')

if (!existsSync(CORPUS)) mkdirSync(CORPUS, { recursive: true })

// 1. Build domain + card indexes from .md files
const allCards: Record<string, unknown>[] = []
const webCards: Record<string, unknown>[] = []
const domainIndex: Record<string, unknown>[] = []
const domainMeta: Record<string, unknown>[] = []
const seenIds = new Set<string>()
const cardsByDomain: [string, Record<string, unknown>[]][] = []

for (const domain of DOMAIN_DIRS) {
  const dir = join(ROOT, domain)
  if (!existsSync(dir)) {
    console.log(`  ⚠ ${domain}/ 不存在，跳过`)
    continue
  }

  // Read _index.md
  const indexFm = readMdFile(join(dir, '_index.md'))
  domainIndex.push(indexFm)
  if (indexFm.domain && indexFm.name && indexFm.nameEn && indexFm.icon) {
    domainMeta.push({
      id: indexFm.domain,
      name: indexFm.name,
      nameEn: indexFm.nameEn,
      icon: indexFm.icon,
    })
  }

  // Read card .md files
  const files = readdirSync(dir).filter(f => f.endsWith('.md') && f !== '_index.md').sort()
  const cards: Record<string, unknown>[] = []

  for (const file of files) {
    const raw = firstDocument(readFileSync(join(dir, file), 'utf-8'))
    const fm = parseFrontmatter(raw)
    if (fm.id) cards.push(fm)
    allCards.push(fm)

    const source = `${domain}/${file}`
    if (!fm.id) {
      errors.push(`${source}: 缺少 frontmatter id`)
      continue
    }
    if (seenIds.has(fm.id as string)) {
      errors.push(`${source}: 卡片 id "${String(fm.id)}" 重复`)
    }
    seenIds.add(fm.id as string)

    const body = raw.replace(/^---\n[\s\S]*?\n---\n?/, '')
    const parsed = parseCardBody(body)
    const webCard = {
      id: fm.id,
      domain: fm.domain,
      title: fm.title,
      titleEn: fm.titleEn,
      summary: parsed.summary,
      summaryEn: parsed.summaryEn,
      detail: parsed.detail,
      detailEn: parsed.detailEn,
      references: parsed.references,
      tips: parsed.tips,
      tipsEn: parsed.tipsEn,
      relatedCards: Array.isArray(fm.relatedCards) ? fm.relatedCards : [],
      difficulty: fm.difficulty,
      icon: fm.icon,
    }
    validateCard(webCard, source)
    webCards.push(webCard)
  }

  cardsByDomain.push([domain, cards])
  console.log(`  · 解析 ${domain}/ (${cards.length} cards)`)
}

if (errors.length) {
  console.error('\n❌ Schema 校验失败，未写入任何文件：\n')
  for (const e of errors) console.error(`  - ${e}`)
  process.exit(1)
}

// 校验通过后才落盘
const kdDir = join(CORPUS, 'knowledge-cards')
if (!existsSync(kdDir)) mkdirSync(kdDir, { recursive: true })
for (const [domain, cards] of cardsByDomain) {
  writeFileSync(
    join(kdDir, `${domain}.json`),
    JSON.stringify({ domain, cardCount: cards.length, cards }, null, 2),
    'utf-8'
  )
  console.log(`  ✓ corpus/knowledge-cards/${domain}.json (${cards.length} cards)`)
}

// Write all-cards.json
writeFileSync(
  join(kdDir, 'all-cards.json'),
  JSON.stringify({ totalCards: allCards.length, cards: allCards }, null, 2),
  'utf-8'
)
console.log(`  ✓ corpus/knowledge-cards/all-cards.json (${allCards.length} cards)`)

// 2. Build domains.json
writeFileSync(
  join(CORPUS, 'domains.json'),
  JSON.stringify({ domains: domainIndex }, null, 2),
  'utf-8'
)
console.log(`  ✓ corpus/domains.json (${domainIndex.length} domains)`)

// 3. Build learning-paths.json
const lpDir = join(ROOT, 'learning-paths')
if (existsSync(lpDir)) {
  const lpFiles = readdirSync(lpDir).filter(f => f.endsWith('.md')).sort()
  const paths = lpFiles.map(f => readMdFile(join(lpDir, f)))
  writeFileSync(
    join(CORPUS, 'learning-paths.json'),
    JSON.stringify({ totalPaths: paths.length, paths }, null, 2),
    'utf-8'
  )
  console.log(`  ✓ corpus/learning-paths.json (${paths.length} paths)`)
}

// 4. Build templates.json
const tDir = join(ROOT, 'templates')
if (existsSync(tDir)) {
  const tFiles = readdirSync(tDir).filter(f => f.endsWith('.md')).sort()
  const templates = tFiles.map(f => readMdFile(join(tDir, f)))
  writeFileSync(
    join(CORPUS, 'templates.json'),
    JSON.stringify({ totalTemplates: templates.length, templates }, null, 2),
    'utf-8'
  )
  console.log(`  ✓ corpus/templates.json (${templates.length} templates)`)
}

// 5. Build prompts.json
const pDir = join(ROOT, 'prompts')
if (existsSync(pDir)) {
  const pFiles = readdirSync(pDir).filter(f => f.endsWith('.md')).sort()
  const prompts = pFiles.map(f => ({
    ...readMdFile(join(pDir, f)),
    filename: basename(f, '.md')
  }))
  writeFileSync(
    join(CORPUS, 'prompts.json'),
    JSON.stringify({ totalPrompts: prompts.length, prompts }, null, 2),
    'utf-8'
  )
  console.log(`  ✓ corpus/prompts.json (${prompts.length} prompts)`)
}

// 6. Update index.json
const index = {
  name: 'Brain DB 脑科学语料库',
  version: '1.0.0',
  generated: new Date().toISOString(),
  source: 'markdown frontmatter',
  stats: {
    totalCards: allCards.length,
    totalDomains: domainIndex.length,
    totalLearningPaths: existsSync(lpDir) ? readdirSync(lpDir).filter(f => f.endsWith('.md')).length : 0,
    totalTemplates: existsSync(tDir) ? readdirSync(tDir).filter(f => f.endsWith('.md')).length : 0,
    totalPrompts: existsSync(pDir) ? readdirSync(pDir).filter(f => f.endsWith('.md')).length : 0,
  },
  structure: {
    'corpus/': 'JSON 索引（自动从 .md 生成）',
    'corpus/knowledge-cards/': '按领域拆分的知识卡片 JSON',
    '*/': '根目录下各领域 .md 文件（主数据源）',
    'learning-paths/': '学习路径 .md 文件',
    'templates/': '模板 .md 文件',
    'prompts/': 'AI Prompt .md 文件',
    'schema.md': '数据模型说明',
    'web/': 'Web UI 前端应用（web/src/data/brainKnowledge.ts 由本脚本生成）'
  }
}

writeFileSync(join(CORPUS, 'index.json'), JSON.stringify(index, null, 2), 'utf-8')
console.log(`  ✓ corpus/index.json`)

// 7. Generate web/src/data/brainKnowledge.ts
// Serialize via JSON.stringify so quotes/newlines/emoji are always safely escaped.
const j = (v: unknown) => JSON.stringify(v)
const cardTs = webCards.map((c) => {
  const arr = (a: unknown) => JSON.stringify(a)
  return `  {
    id: ${j(c.id)},
    domain: ${j(c.domain)},
    title: ${j(c.title)},
    titleEn: ${j(c.titleEn)},
    summary: ${j(c.summary)},
    summaryEn: ${j(c.summaryEn)},
    detail: ${j(c.detail)},
    detailEn: ${j(c.detailEn)},
    references: ${arr(c.references)},
    tips: ${arr(c.tips)},
    tipsEn: ${arr(c.tipsEn)},
    relatedCards: ${arr(c.relatedCards)},
    difficulty: ${j(c.difficulty)},
    icon: ${j(c.icon)},
  },`
}).join('\n')

const domainTs = domainMeta
  .map((d) => `  { id: ${j(d.id)}, name: ${j(d.name)}, nameEn: ${j(d.nameEn)}, icon: ${j(d.icon)} },`)
  .join('\n')

const tsSource = `/**
 * AUTO-GENERATED by scripts/build-corpus.ts — DO NOT EDIT MANUALLY
 * 内容真源是仓库根目录各领域的 .md 文件；修改后运行 \`npm run build:corpus\` 重新生成本文件。
 */
import type { BrainKnowledgeCard, BrainDomain } from '@/types'

export const BRAIN_DOMAINS: { id: BrainDomain; name: string; nameEn: string; icon: string }[] = [
${domainTs}
]

export const brainKnowledgeCards: BrainKnowledgeCard[] = [
${cardTs}
]

export function getCardById(id: string): BrainKnowledgeCard | undefined {
  return brainKnowledgeCards.find((c) => c.id === id)
}

export function getCardsByDomain(domain: BrainDomain): BrainKnowledgeCard[] {
  return brainKnowledgeCards.filter((c) => c.domain === domain)
}

export function searchCards(query: string, language: 'zh' | 'en'): BrainKnowledgeCard[] {
  const q = query.trim().toLowerCase()
  if (!q) return brainKnowledgeCards
  return brainKnowledgeCards.filter((c) => {
    const fields =
      language === 'zh'
        ? [c.title, c.summary, c.detail]
        : [c.titleEn, c.summaryEn, c.detailEn]
    return fields.some((f) => f.toLowerCase().includes(q))
  })
}
`

writeFileSync(WEB_DATA, tsSource, 'utf-8')
console.log(`  ✓ web/src/data/brainKnowledge.ts (${webCards.length} cards)`)

console.log(`\n✅ 构建完成！共 ${allCards.length} 张卡片、${domainIndex.length} 个领域\n`)
