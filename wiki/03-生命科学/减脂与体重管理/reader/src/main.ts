import './style.css';
import MarkdownIt from 'markdown-it';

interface TreeFile { path: string; title: string; label?: string }
interface TreeDir { name: string; label?: string; collapsed?: boolean; dirs: TreeDir[]; files: TreeFile[] }
interface SearchEntry { path: string; title: string; excerpt: string }

const md: MarkdownIt = new MarkdownIt({ html: false, linkify: true, breaks: false });

// add ids to headings after render
function addHeadingIds(container: HTMLElement) {
  container.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach((h) => {
    if (!h.id) h.id = (h.textContent || '').trim().replace(/\s+/g, '-');
  });
}

const app = document.getElementById('app')!;
app.innerHTML = `
  <div id="overlay"></div>
  <aside id="sidebar">
    <div class="brand">📖 Fat Looser 知识库</div>
    <input id="search-box" type="search" placeholder="搜索文档…（/ 或 ⌘K）" autocomplete="off" />
    <nav class="tree" id="tree"></nav>
  </aside>
  <div id="search-results"></div>
  <div id="main">
    <header id="topbar">
      <button id="menu-btn" aria-label="目录">☰</button>
      <div id="doc-title">加载中…</div>
      <div id="progress-bar"></div>
    </header>
    <div id="content-wrap">
      <article id="content"></article>
      <aside id="toc"></aside>
    </div>
  </div>
  <button id="back-top" title="返回顶部">↑</button>
`;

const treeEl = document.getElementById('tree')!;
const contentEl = document.getElementById('content')!;
const tocEl = document.getElementById('toc')!;
const titleEl = document.getElementById('doc-title')!;
const sidebarEl = document.getElementById('sidebar')!;
const overlayEl = document.getElementById('overlay')!;
const searchBox = document.getElementById('search-box') as HTMLInputElement;
const searchResults = document.getElementById('search-results')!;
const backTop = document.getElementById('back-top')!;
const progressBar = document.getElementById('progress-bar')!;

let manifest: { tree: TreeDir; order: string[]; defaultFile: string };
let searchIndex: SearchEntry[] = [];
const titleByPath = new Map<string, string>();

function collectTitles(node: TreeDir) {
  for (const f of node.files) titleByPath.set(f.path, f.title);
  node.dirs.forEach(collectTitles);
}

function closeMobileSidebar() {
  sidebarEl.classList.remove('open');
  overlayEl.classList.remove('show');
}

function renderTree(node: TreeDir, depth = 0): string {
  const items: string[] = [];
  for (const f of node.files) {
    items.push(`<li><a class="file" data-path="${esc(f.path)}" href="#/${encodeURI(f.path)}">${esc(f.label || f.title)}</a></li>`);
  }
  for (const d of node.dirs) {
    const collapsed = d.collapsed === true || (d.collapsed !== false && depth >= 1);
    items.push(
      `<li class="dir${collapsed ? ' collapsed' : ''}"><div class="dir-label"><span class="caret">▼</span><span>${esc(d.label || d.name)}</span></div>${renderTree(d, depth + 1)}</li>`
    );
  }
  return `<ul>${items.join('')}</ul>`;
}

function esc(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function resolveRel(base: string, rel: string): string {
  const baseDir = base.split('/').slice(0, -1);
  for (const seg of rel.split('/')) {
    if (seg === '.' || seg === '') continue;
    if (seg === '..') baseDir.pop();
    else baseDir.push(seg);
  }
  return baseDir.join('/');
}

function currentRoute(): { file: string; anchor: string } {
  let h = location.hash.replace(/^#\/?/, '');
  let anchor = '';
  const i = h.indexOf('#');
  if (i >= 0) {
    anchor = h.slice(i + 1);
    h = h.slice(0, i);
  }
  return { file: decodeURI(h), anchor: decodeURIComponent(anchor) };
}

function setActive(path: string) {
  treeEl.querySelectorAll('a.file').forEach((a) => {
    a.classList.toggle('active', (a as HTMLElement).dataset.path === path);
  });
  const active = treeEl.querySelector('a.file.active');
  if (active) {
    let p = active.parentElement;
    while (p && p !== treeEl) {
      if (p.classList.contains('dir')) p.classList.remove('collapsed');
      p = p.parentElement;
    }
    (active as HTMLElement).scrollIntoView({ block: 'nearest' });
  }
}

async function loadDoc(path: string, anchor: string) {
  if (!path) {
    location.hash = '#/' + encodeURI(manifest.defaultFile);
    return;
  }
  contentEl.innerHTML = '<div id="loading-box">加载中…</div>';
  try {
    const res = await fetch('content/' + encodeURI(path));
    if (!res.ok) throw new Error(String(res.status));
    const text = await res.text();
    contentEl.innerHTML = md.render(text);
    addHeadingIds(contentEl);
    rewriteLinks(path);
    appendPrevNext(path);
    buildToc();
    const title = titleByPath.get(path) || path.split('/').pop() || path;
    titleEl.textContent = title;
    document.title = `${title} · Fat Looser 知识库`;
    setActive(path);
    closeMobileSidebar();
    if (anchor) {
      requestAnimationFrame(() => scrollToAnchor(anchor));
    } else {
      window.scrollTo({ top: 0 });
    }
  } catch {
    contentEl.innerHTML = `<div id="error-box"><h2>😕 文档加载失败</h2><p>无法加载 <code>${esc(path)}</code>（文件不存在或网络错误）。</p><p><a href="#/${encodeURI(manifest.defaultFile)}">返回首页</a></p></div>`;
    tocEl.innerHTML = '';
    titleEl.textContent = '加载失败';
  }
  updateProgress();
}

// 页面底部：上一篇 / 下一篇（按 manifest.order 策展顺序）
function appendPrevNext(path: string) {
  const order = manifest.order || [];
  const i = order.indexOf(path);
  if (i < 0) return;
  const prev = i > 0 ? order[i - 1] : null;
  const next = i < order.length - 1 ? order[i + 1] : null;
  if (!prev && !next) return;
  const nav = document.createElement('nav');
  nav.className = 'prev-next';
  nav.innerHTML = `
    ${prev ? `<a class="prev" href="#/${encodeURI(prev)}"><span class="pn-label">← 上一篇</span><span class="pn-title">${esc(titleByPath.get(prev) || prev)}</span></a>` : '<span></span>'}
    ${next ? `<a class="next" href="#/${encodeURI(next)}"><span class="pn-label">下一篇 →</span><span class="pn-title">${esc(titleByPath.get(next) || next)}</span></a>` : '<span></span>'}
  `;
  contentEl.appendChild(nav);
}

// 右侧页内目录（h2/h3），当前阅读位置高亮
let tocObserver: IntersectionObserver | null = null;
function buildToc() {
  tocObserver?.disconnect();
  tocEl.innerHTML = '';
  const headings = [...contentEl.querySelectorAll('h2, h3')] as HTMLElement[];
  if (headings.length < 2) return;
  const list = headings
    .map(
      (h) =>
        `<a class="toc-${h.tagName.toLowerCase()}" data-id="${esc(h.id)}" href="javascript:void 0">${esc(h.textContent || '')}</a>`
    )
    .join('');
  tocEl.innerHTML = `<div class="toc-title">本页目录</div><div class="toc-list">${list}</div>`;
  tocEl.querySelectorAll('a').forEach((a) => {
    a.addEventListener('click', () => {
      document.getElementById((a as HTMLElement).dataset.id!)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
  const links = new Map([...tocEl.querySelectorAll('a')].map((a) => [(a as HTMLElement).dataset.id!, a]));
  tocObserver = new IntersectionObserver(
    (entries) => {
      for (const en of entries) {
        if (en.isIntersecting) {
          tocEl.querySelectorAll('a.active').forEach((x) => x.classList.remove('active'));
          links.get((en.target as HTMLElement).id)?.classList.add('active');
        }
      }
    },
    { rootMargin: '-60px 0px -70% 0px' }
  );
  headings.forEach((h) => tocObserver!.observe(h));
}

function scrollToAnchor(anchor: string) {
  const target =
    document.getElementById(anchor) ||
    [...contentEl.querySelectorAll('h1,h2,h3,h4,h5,h6')].find(
      (h) => (h.textContent || '').trim() === anchor || h.id === anchor
    );
  target?.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function rewriteLinks(currentPath: string) {
  contentEl.querySelectorAll('a[href]').forEach((a) => {
    const href = a.getAttribute('href') || '';
    if (/^https?:\/\//i.test(href)) {
      a.setAttribute('target', '_blank');
      a.setAttribute('rel', 'noopener noreferrer');
      return;
    }
    if (href.startsWith('#')) {
      a.addEventListener('click', (e) => {
        e.preventDefault();
        scrollToAnchor(decodeURIComponent(href.slice(1)));
      });
      return;
    }
    const [relPath, anchor] = href.split('#');
    if (/\.md($|\?)/i.test(relPath) || relPath === '' ) {
      const resolved = resolveRel(currentPath, decodeURIComponent(relPath));
      if (!resolved.endsWith('.md')) return;
      a.addEventListener('click', (e) => {
        e.preventDefault();
        location.hash = '#/' + encodeURI(resolved) + (anchor ? '#' + encodeURIComponent(anchor) : '');
      });
    }
  });
}

function updateProgress() {
  const doc = document.documentElement;
  const max = doc.scrollHeight - window.innerHeight;
  const pct = max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0;
  progressBar.style.width = pct + '%';
  backTop.classList.toggle('show', window.scrollY > 400);
}

function runSearch(q: string) {
  q = q.trim().toLowerCase();
  if (!q) {
    searchResults.classList.remove('open');
    searchResults.innerHTML = '';
    return;
  }
  const titleHits = searchIndex.filter((e) => e.title.toLowerCase().includes(q));
  const bodyHits = searchIndex.filter(
    (e) => !e.title.toLowerCase().includes(q) && e.excerpt.toLowerCase().includes(q)
  );
  const hits = [...titleHits, ...bodyHits].slice(0, 20);
  searchResults.innerHTML = hits.length
    ? hits
        .map(
          (e) =>
            `<a href="#/${encodeURI(e.path)}"><div class="t">${esc(e.title)}</div><div class="e">${esc(e.excerpt.slice(0, 80))}…</div></a>`
        )
        .join('')
    : '<div class="empty">没有匹配的文档</div>';
  searchResults.classList.add('open');
}

async function init() {
  try {
    const [m, s] = await Promise.all([
      fetch('manifest.json').then((r) => r.json()),
      fetch('search-index.json').then((r) => r.json()),
    ]);
    manifest = m;
    searchIndex = s;
  } catch {
    contentEl.innerHTML = '<div id="error-box"><h2>初始化失败</h2><p>无法加载 manifest.json，请重新构建。</p></div>';
    return;
  }
  collectTitles(manifest.tree);
  treeEl.innerHTML = renderTree(manifest.tree);

  treeEl.addEventListener('click', (e) => {
    const label = (e.target as HTMLElement).closest('.dir-label');
    if (label) {
      label.parentElement!.classList.toggle('collapsed');
    }
  });

  document.getElementById('menu-btn')!.addEventListener('click', () => {
    sidebarEl.classList.add('open');
    overlayEl.classList.add('show');
  });
  overlayEl.addEventListener('click', closeMobileSidebar);
  searchResults.addEventListener('click', () => searchResults.classList.remove('open'));
  searchBox.addEventListener('input', () => runSearch(searchBox.value));
  document.addEventListener('click', (e) => {
    if (!searchResults.contains(e.target as Node) && e.target !== searchBox) {
      searchResults.classList.remove('open');
    }
  });
  backTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  window.addEventListener('scroll', updateProgress, { passive: true });

  // / 或 Cmd/Ctrl+K 聚焦搜索框
  document.addEventListener('keydown', (e) => {
    const inInput = /^(INPUT|TEXTAREA)$/.test((e.target as HTMLElement).tagName);
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      searchBox.focus();
      searchBox.select();
    } else if (e.key === '/' && !inInput) {
      e.preventDefault();
      searchBox.focus();
    } else if (e.key === 'Escape' && document.activeElement === searchBox) {
      searchBox.blur();
      searchResults.classList.remove('open');
    }
  });

  const route = () => {
    const { file, anchor } = currentRoute();
    loadDoc(file, anchor);
  };
  window.addEventListener('hashchange', route);
  route();
}

init();
