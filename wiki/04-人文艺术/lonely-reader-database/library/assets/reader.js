/* 孤独读者 · 知识库阅读站 —— hash 路由 SPA 客户端
 * #/            首页（外壳内静态渲染）
 * #/d/<rel>     文档
 * #/i/<dir>     目录索引
 */
(() => {
  "use strict";

  const SITE_NAME = "孤独读者 · 知识库";
  const DOC_COUNT = window.__DOC_COUNT__ || 0;
  const STAMP = window.__STAMP__ || "";
  const Q = STAMP ? `?v=${STAMP}` : "";

  const $ = (sel, el) => (el || document).querySelector(sel);
  const $$ = (sel, el) => Array.from((el || document).querySelectorAll(sel));
  const esc = (s) =>
    String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* ── URL 编码（与构建期 urllib.parse.quote(safe="/") 对齐）──────── */

  const SUB = { "!": "%21", "*": "%2A", "'": "%27", "(": "%28", ")": "%29" };
  const encodeSeg = (s) => encodeURIComponent(s).replace(/[!*'()]/g, (c) => SUB[c]);
  const encodePath = (s) => String(s).split("/").map(encodeSeg).join("/");
  const docRoute = (rel) => "#/d/" + encodePath(rel);
  const dirRoute = (rel) => (rel ? "#/i/" + encodePath(rel) : "#/");
  const safeDecode = (s) => {
    try {
      return decodeURIComponent(s);
    } catch (e) {
      return s;
    }
  };
  const decodePath = (s) => String(s).split("/").map(safeDecode).join("/");

  function parseHash() {
    let raw = location.hash || "";
    if (raw.charAt(0) === "#") raw = raw.slice(1);
    let frag = "";
    const i = raw.indexOf("#");
    if (i >= 0) {
      frag = raw.slice(i + 1);
      raw = raw.slice(0, i);
    }
    if (!raw || raw === "/") return { view: "home", frag };
    if (raw.indexOf("/d/") === 0) return { view: "doc", rel: decodePath(raw.slice(3)), frag };
    if (raw.indexOf("/i/") === 0) return { view: "dir", dir: decodePath(raw.slice(3)), frag };
    return { view: "none", frag };
  }

  /* ── 状态 ───────────────────────────────── */

  const state = {
    nav: null,
    dirMap: {},
    titles: {},
    pos: {},
    order: [],
    chunkEnds: [],
    chunks: {},
    loading: {},
    current: null,
    renderedDoc: null,
    navEls: new Map(),
    dirEls: new Map(),
  };

  const navTree = $("#nav-tree");
  const viewHome = $("#view-home");
  const viewDir = $("#view-dir");
  const viewPage = $("#view-page");
  const contentEl = $("#content");
  const docEl = $("#doc");

  /* ── 数据加载 ───────────────────────────── */

  function indexNode(node) {
    if (node.p === "#/") state.dirMap[""] = node;
    else if (node.p && node.p.indexOf("#/i/") === 0) state.dirMap[decodePath(node.p.slice(4))] = node;
    for (const d of node.d || []) state.titles[d.r] = d.t;
    for (const c of node.c || []) indexNode(c);
  }

  function ensureNav() {
    if (state.nav) return Promise.resolve(state.nav);
    return fetch(`/assets/nav.json${Q}`)
      .then((r) => r.json())
      .then((data) => {
        state.nav = data;
        indexNode(data);
        state.order = data.f || [];
        state.chunkEnds = data.cs || [];
        state.order.forEach((rel, i) => {
          state.pos[rel] = i;
        });
        return data;
      });
  }

  function chunkIndexFor(rel) {
    const i = state.pos[rel];
    if (i == null) return -1;
    for (let k = 0; k < state.chunkEnds.length; k++) {
      if (i < state.chunkEnds[k]) return k;
    }
    return -1;
  }

  function loadChunk(i) {
    if (i < 0) return Promise.resolve(null);
    if (state.chunks[i]) return Promise.resolve(state.chunks[i]);
    if (!state.loading[i]) {
      state.loading[i] = fetch(`/assets/c-${i}.json${Q}`)
        .then((r) => r.json())
        .then((data) => {
          state.chunks[i] = data;
          return data;
        })
        .catch(() => {
          state.loading[i] = null;
          return null;
        });
    }
    return state.loading[i];
  }

  /* ── 侧栏目录 ───────────────────────────── */

  function docHtml(doc) {
    return `<a class="nav-doc" data-rel="${esc(doc.r)}" href="${esc(doc.p)}" title="${esc(doc.t)}">${esc(doc.t)}</a>`;
  }

  function dirHtml(node) {
    const kids = [];
    for (const child of node.c || []) kids.push(dirHtml(child));
    for (const doc of node.d || []) kids.push(docHtml(doc));
    if (!kids.length) return "";
    return (
      `<details class="nav-dir" data-dir="${esc(node.p)}">` +
      `<summary><span class="nav-name" title="${esc(node.t)}">${esc(node.t)}</span>` +
      `<span class="nav-count">${node.n}</span></summary>` +
      `<div class="nav-kids">${kids.join("")}</div></details>`
    );
  }

  function renderNav() {
    if (!navTree || !state.nav) return;
    const rootDocs = (state.nav.d || []).map(docHtml).join("");
    const dirs = (state.nav.c || []).map(dirHtml).join("");
    navTree.innerHTML = rootDocs + dirs || '<p class="nav-loading">暂无文档</p>';
    state.navEls = new Map();
    $$("a.nav-doc[data-rel]", navTree).forEach((a) => state.navEls.set(a.getAttribute("data-rel"), a));
    state.dirEls = new Map();
    $$("details.nav-dir[data-dir]", navTree).forEach((d) => state.dirEls.set(d.getAttribute("data-dir"), d));
  }

  function renderFilter(q) {
    if (!navTree) return;
    if (!q) return renderNav();
    const needle = q.toLowerCase();
    const flat = [];
    const walk = (node) => {
      for (const doc of node.d || []) {
        if (doc.t.toLowerCase().includes(needle) || doc.r.toLowerCase().includes(needle)) flat.push(doc);
      }
      for (const child of node.c || []) walk(child);
    };
    if (state.nav) walk(state.nav);
    const cur = state.current;
    navTree.innerHTML = flat.length
      ? flat
          .slice(0, 400)
          .map(
            (d) =>
              `<a class="nav-doc${d.r === cur ? " is-active" : ""}" data-rel="${esc(d.r)}" href="${esc(d.p)}" title="${esc(d.r)}">${esc(d.t)}</a>`
          )
          .join("")
      : '<p class="nav-loading">没有匹配的文档</p>';
    state.navEls = new Map();
    $$("a.nav-doc[data-rel]", navTree).forEach((a) => state.navEls.set(a.getAttribute("data-rel"), a));
    state.dirEls = new Map();
  }

  function openPath(rel, includeSelf) {
    const parts = rel ? rel.split("/") : [];
    let acc = "";
    const stop = includeSelf ? parts.length : parts.length - 1;
    for (let i = 0; i < stop; i++) {
      acc = acc ? `${acc}/${parts[i]}` : parts[i];
      const el = state.dirEls.get(dirRoute(acc));
      if (el) el.open = true;
    }
  }

  function applyActive() {
    for (const el of state.navEls.values()) el.classList.remove("is-active");
    for (const el of state.dirEls.values()) {
      const s = el.querySelector("summary");
      if (s) s.classList.remove("is-active");
    }
    const p = parseHash();
    if (p.view === "doc") {
      const el = state.navEls.get(p.rel);
      if (el) {
        el.classList.add("is-active");
        openPath(p.rel, false);
        scrollIntoViewIfNeeded(el, navTree);
      }
    } else if (p.view === "dir" && p.dir) {
      const el = state.dirEls.get(dirRoute(p.dir));
      if (el) {
        openPath(p.dir, true);
        const s = el.querySelector("summary");
        if (s) s.classList.add("is-active");
        scrollIntoViewIfNeeded(s || el, navTree);
      }
    }
  }

  function scrollIntoViewIfNeeded(el, box) {
    if (!el || !box) return;
    const r = el.getBoundingClientRect();
    const b = box.getBoundingClientRect();
    if (r.top < b.top + 8 || r.bottom > b.bottom - 8) el.scrollIntoView({ block: "center" });
  }

  /* ── 视图切换 ───────────────────────────── */

  function setView(kind) {
    const cls = kind === "doc" ? "doc-page" : kind === "dir" ? "index-page" : "home";
    document.body.classList.remove("home", "index-page", "doc-page");
    document.body.classList.add(cls);
    viewHome.hidden = kind !== "home";
    viewDir.hidden = kind !== "dir";
    viewPage.hidden = kind !== "doc";
  }

  function setToc(html) {
    const toc = $("#toc");
    const body = $("#toc-body");
    body.innerHTML = html || "";
    toc.hidden = !html;
    contentEl.classList.toggle("no-toc", !html);
    setupTocSpy();
  }

  function tocHtml() {
    const heads = $$("h2[id], h3[id]", docEl);
    if (heads.length < 3) return "";
    const items = [];
    let cur = null;
    for (const h of heads) {
      const a = `<a href="#${encodeURIComponent(h.id)}">${esc(h.textContent.trim())}</a>`;
      if (h.tagName === "H2" || !cur) {
        cur = { a, kids: [] };
        items.push(cur);
      } else {
        cur.kids.push(a);
      }
    }
    return (
      "<ul>" +
      items
        .map((it) => `<li>${it.a}${it.kids.length ? `<ul>${it.kids.map((k) => `<li>${k}</li>`).join("")}</ul>` : ""}</li>`)
        .join("") +
      "</ul>"
    );
  }

  let spy = null;

  function setupTocSpy() {
    if (spy) {
      window.removeEventListener("scroll", spy);
      spy = null;
    }
    const links = $$("#toc-body a");
    if (!links.length) return;
    const map = new Map();
    for (const a of links) {
      const id = safeDecode(a.getAttribute("href").slice(1));
      const el = document.getElementById(id);
      if (el) map.set(el, a);
    }
    if (!map.size) return;
    let current = null;
    const setActive = (a) => {
      if (current === a) return;
      if (current) current.classList.remove("is-active");
      current = a;
      if (!a) return;
      a.classList.add("is-active");
      const box = a.closest(".toc-body");
      if (box && (a.offsetTop < box.scrollTop || a.offsetTop > box.scrollTop + box.clientHeight - 40)) {
        box.scrollTop = a.offsetTop - box.clientHeight / 2;
      }
    };
    const onScroll = () => {
      let best = null;
      for (const el of map.keys()) {
        if (el.getBoundingClientRect().top <= 120) best = el;
        else break;
      }
      setActive(best ? map.get(best) : links[0]);
    };
    spy = onScroll;
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ── 文档 / 目录页渲染 ──────────────────── */

  function scrollToAnchor(frag, smooth) {
    const id = frag ? safeDecode(frag) : "";
    const el = id ? document.getElementById(id) : null;
    const html = document.documentElement;
    const prev = html.style.scrollBehavior;
    if (!smooth) html.style.scrollBehavior = "auto";
    if (el) {
      const top = el.getBoundingClientRect().top + window.scrollY - 76;
      window.scrollTo(0, Math.max(0, top));
    } else {
      window.scrollTo(0, 0);
    }
    if (!smooth) html.style.scrollBehavior = prev;
  }

  function crumbHtml(rel) {
    const parts = rel.split("/");
    parts.pop();
    if (!parts.length) return "";
    const out = ['<a href="#/">全部文档</a>'];
    let acc = "";
    for (const p of parts) {
      acc = acc ? `${acc}/${p}` : p;
      out.push('<span class="sep">/</span>');
      out.push(`<a href="${dirRoute(acc)}">${esc(p)}</a>`);
    }
    return out.join("");
  }

  function pagerHtml(rel) {
    const i = state.pos[rel];
    if (i == null) return "";
    const prev = i > 0 ? state.order[i - 1] : null;
    const next = i + 1 < state.order.length ? state.order[i + 1] : null;
    if (!prev && !next) return "";
    const cell = (r, cls, label) =>
      r
        ? `<a class="pager-item ${cls}" href="${docRoute(r)}"><span class="pager-k">${label}</span><span class="pager-t">${esc(
            state.titles[r] || r
          )}</span></a>`
        : '<span class="pager-item pager-empty"></span>';
    return cell(prev, "pager-prev", "← 上一篇") + cell(next, "pager-next", "下一篇 →");
  }

  function pageChrome(rel, payload) {
    const chips = $("#chips");
    if (payload.c) {
      chips.innerHTML = payload.c;
      chips.hidden = false;
    } else {
      chips.innerHTML = "";
      chips.hidden = true;
    }
    const crumbs = $("#crumbs");
    const cr = crumbHtml(rel);
    crumbs.innerHTML = cr;
    crumbs.hidden = !cr;
    const pager = $("#pager");
    const pg = pagerHtml(rel);
    pager.innerHTML = pg;
    pager.hidden = !pg;
  }

  function renderMiss(rel) {
    setView("doc");
    state.current = null;
    state.renderedDoc = null;
    docEl.innerHTML = `<h1>文档未找到</h1><p class="doc-miss">无法载入「${esc(rel)}」。<a href="#/">返回全部文档</a></p>`;
    $("#crumbs").hidden = true;
    $("#chips").hidden = true;
    $("#pager").hidden = true;
    setToc("");
    document.title = "文档未找到 · " + SITE_NAME;
    applyActive();
    updateProgress();
  }

  function renderDoc(rel, frag) {
    if (state.renderedDoc === rel) {
      state.current = rel;
      applyActive();
      scrollToAnchor(frag, false);
      updateProgress();
      return;
    }
    const idx = chunkIndexFor(rel);
    setView("doc");
    setToc("");
    docEl.innerHTML = '<p class="nav-loading">正在载入…</p>';
    document.title = (state.titles[rel] || rel) + " · " + SITE_NAME;
    if (idx < 0) return renderMiss(rel);
    loadChunk(idx).then((chunk) => {
      const now = parseHash();
      if (now.view !== "doc" || now.rel !== rel) return;
      const payload = chunk && chunk[rel];
      if (!payload) return renderMiss(rel);
      state.current = rel;
      state.renderedDoc = rel;
      docEl.innerHTML = payload.h;
      pageChrome(rel, payload);
      setToc(tocHtml());
      applyActive();
      scrollToAnchor(frag, false);
      updateProgress();
    });
  }

  function renderDir(dir) {
    setView("dir");
    state.current = null;
    state.renderedDoc = null;
    setToc("");
    const node = state.dirMap[dir];
    const name = dir ? dir.split("/").pop() : "全部文档";
    if (!node) {
      viewDir.innerHTML =
        `<main class="main" id="main-dir"><section class="dir-head"><h1>目录未找到</h1>` +
        `<p class="dir-meta">${esc(dir || "全部文档")}</p></section>` +
        '<p class="doc-miss"><a href="#/">返回全部文档</a></p></main>';
    } else {
      const kids = (node.c || []).map(
        (c) =>
          `<li><a class="dir-link" href="${esc(c.p)}"><span class="dir-name">${esc(c.t)}</span>` +
          `<span class="dir-count">${c.n.toLocaleString()} 篇</span></a></li>`
      );
      const docs = (node.d || []).map(
        (d) => `<li><a class="doc-link" href="${esc(d.p)}"><span class="doc-link-t">${esc(d.t)}</span></a></li>`
      );
      let html =
        `<section class="dir-head"><h1>${esc(name)}</h1>` +
        `<p class="dir-meta">共 ${(node.n || 0).toLocaleString()} 篇文档</p></section>`;
      if (kids.length) html += `<h2 class="sec-h2">下级目录</h2><ul class="dir-list">${kids.join("")}</ul>`;
      if (docs.length) html += `<h2 class="sec-h2">本级文档 · ${docs.length} 篇</h2><ul class="doc-list">${docs.join("")}</ul>`;
      if (!kids.length && !docs.length) html += '<p class="doc-miss">此目录暂无文档</p>';
      viewDir.innerHTML = `<main class="main" id="main-dir">${html}</main>`;
    }
    document.title = name + " · " + SITE_NAME;
    window.scrollTo(0, 0);
    applyActive();
    updateProgress();
  }

  function renderHome() {
    setView("home");
    state.current = null;
    state.renderedDoc = null;
    setToc("");
    document.title = SITE_NAME;
    window.scrollTo(0, 0);
    applyActive();
    updateProgress();
  }

  function route() {
    if (document.documentElement.className) document.documentElement.className = "";
    const p = parseHash();
    if (p.view === "doc") return renderDoc(p.rel, p.frag);
    if (p.view === "dir") return renderDir(p.dir);
    if (p.view === "home") return renderHome();
    return undefined;
  }

  /* ── 链接拦截 ───────────────────────────── */

  document.addEventListener(
    "click",
    (e) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest("a[href]");
      if (!a || (a.target && a.target !== "_self") || a.hasAttribute("download")) return;
      const href = a.getAttribute("href");
      if (!href) return;
      if (href === "#main") {
        e.preventDefault();
        const t = state.current ? docEl : viewHome;
        if (t) t.scrollIntoView({ block: "start" });
        return;
      }
      if (href.indexOf("#/") === 0) {
        if (a.closest("#search-results")) closeSearch();
        if (location.hash === href) {
          e.preventDefault();
          route();
        }
        return;
      }
      if (href.charAt(0) === "#") {
        e.preventDefault();
        const frag = href.slice(1);
        scrollToAnchor(frag, true);
        if (state.current) history.replaceState(null, "", docRoute(state.current) + "#" + frag);
      }
    },
    true
  );

  /* ── 移动端抽屉 ─────────────────────────── */

  function setDrawer(open) {
    document.body.classList.toggle("nav-open", open);
    const btn = $("#menu-btn");
    const scrim = $("#scrim");
    if (btn) btn.setAttribute("aria-expanded", String(open));
    if (scrim) scrim.hidden = !open;
  }

  function setupDrawer() {
    const btn = $("#menu-btn");
    const scrim = $("#scrim");
    if (!btn || !scrim) return;
    btn.addEventListener("click", () => setDrawer(!document.body.classList.contains("nav-open")));
    scrim.addEventListener("click", () => setDrawer(false));
    navTree &&
      navTree.addEventListener("click", (e) => {
        if (e.target.closest("a.nav-doc") && window.innerWidth <= 900) setDrawer(false);
      });
  }

  /* ── 侧栏筛选 ───────────────────────────── */

  function setupNavFilter() {
    const filter = $("#nav-filter");
    if (!filter) return;
    let timer = 0;
    filter.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(() => renderFilter(filter.value.trim()), 120);
    });
    filter.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        filter.value = "";
        renderFilter("");
      }
    });
  }

  /* ── 进度条 ─────────────────────────────── */

  let rafId = 0;

  function onScroll() {
    if (rafId) return;
    rafId = requestAnimationFrame(() => {
      rafId = 0;
      updateProgress();
    });
  }

  function updateProgress() {
    const bar = $("#progress");
    if (!bar) return;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = max > 0 ? `${Math.min(100, (window.scrollY / max) * 100)}%` : "0";
  }

  /* ── 搜索 ───────────────────────────────── */

  const modal = $("#search-modal");
  const searchInput = $("#search-input");
  const results = $("#search-results");
  let index = null;
  let loading = false;
  let sel = 0;
  let hits = [];

  function loadIndex() {
    if (index) return Promise.resolve(index);
    if (loading) return loading;
    loading = fetch(`/assets/search.json${Q}`)
      .then((r) => r.json())
      .then((data) => {
        index = data;
        return data;
      })
      .catch(() => {
        index = [];
        return index;
      });
    return loading;
  }

  function scoreOf(entry, terms) {
    const t = entry.t.toLowerCase();
    const g = (entry.g || "").toLowerCase();
    const x = (entry.x || "").toLowerCase();
    const u = entry.u.toLowerCase();
    let score = 0;
    for (const term of terms) {
      let s = 0;
      if (t.includes(term)) s += 24;
      if (t.startsWith(term)) s += 12;
      if (g.includes(term)) s += 8;
      if (x.includes(term)) s += 4;
      if (u.includes(term)) s += 3;
      if (!s) return 0;
      score += s;
    }
    return score;
  }

  function mark(text, terms) {
    let out = esc(text);
    for (const term of terms) {
      if (!term) continue;
      const re = new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "gi");
      out = out.replace(re, (m) => `<mark>${m}</mark>`);
    }
    return out;
  }

  function renderResults() {
    if (!results) return;
    if (!hits.length) {
      results.innerHTML = searchInput.value.trim()
        ? '<p class="search-empty">没有找到匹配的文档</p>'
        : `<p class="search-empty">输入关键词检索 ${DOC_COUNT.toLocaleString()} 篇文档（标题 / 标签 / 摘要）</p>`;
      return;
    }
    const terms = searchInput.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    results.innerHTML = hits
      .map(
        (e, i) =>
          `<a class="search-item${i === sel ? " sel" : ""}" href="${esc(e.u)}">` +
          `<span class="si-t">${mark(e.t, terms)}</span>` +
          `<span class="si-p">${esc(safeDecode(e.u.replace(/^#\/d\//, "")))}</span>` +
          (e.x ? `<span class="si-x">${mark(e.x, terms)}</span>` : "") +
          `</a>`
      )
      .join("");
    const cur = $(".search-item.sel", results);
    if (cur) cur.scrollIntoView({ block: "nearest" });
  }

  function runSearch() {
    const raw = searchInput.value.trim().toLowerCase();
    if (!raw) {
      hits = [];
      sel = 0;
      renderResults();
      return;
    }
    const terms = raw.split(/\s+/).filter(Boolean);
    hits = (index || [])
      .map((e) => ({ e, s: scoreOf(e, terms) }))
      .filter((r) => r.s > 0)
      .sort((a, b) => b.s - a.s || a.e.t.length - b.e.t.length)
      .slice(0, 60)
      .map((r) => r.e);
    sel = 0;
    renderResults();
  }

  function openSearch() {
    if (!modal) return;
    modal.hidden = false;
    document.body.style.overflow = "hidden";
    searchInput.value = "";
    searchInput.focus();
    results.innerHTML = '<p class="search-empty">正在载入索引…</p>';
    loadIndex().then(runSearch);
  }

  function closeSearch() {
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    document.body.style.overflow = "";
  }

  function setupSearch() {
    if (!modal) return;
    const openBtn = $("#search-btn");
    const homeBtn = $("#home-search");
    if (openBtn) openBtn.addEventListener("click", openSearch);
    if (homeBtn) homeBtn.addEventListener("click", openSearch);
    $$(".search-panel").forEach((p) => p.addEventListener("click", (e) => e.stopPropagation()));
    modal.addEventListener("click", closeSearch);
    searchInput.addEventListener("input", () => {
      loadIndex().then(runSearch);
    });
    searchInput.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!hits.length) return;
        sel = (sel + (e.key === "ArrowDown" ? 1 : hits.length - 1)) % hits.length;
        renderResults();
      } else if (e.key === "Enter") {
        const hit = hits[sel];
        if (hit) {
          closeSearch();
          if (location.hash === hit.u) route();
          else location.hash = hit.u;
        }
      } else if (e.key === "Escape") {
        closeSearch();
      }
    });
    document.addEventListener("keydown", (e) => {
      const typing = /^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement && document.activeElement.tagName) || "");
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        modal.hidden ? openSearch() : closeSearch();
      } else if (e.key === "/" && !typing && modal.hidden) {
        e.preventDefault();
        openSearch();
      } else if (e.key === "Escape" && !modal.hidden) {
        closeSearch();
      }
    });
  }

  /* ── 主题切换（默认浅色 · 可选深色）─────── */

  function syncThemeUI() {
    const dark = document.documentElement.dataset.theme === "dark";
    const btn = $("[data-theme-toggle]");
    if (btn) {
      const label = dark ? "切换到浅色模式" : "切换到深色模式";
      btn.setAttribute("aria-pressed", String(dark));
      btn.setAttribute("aria-label", label);
      btn.setAttribute("title", label);
    }
    const meta = document.getElementById("meta-theme-color");
    if (meta) meta.setAttribute("content", dark ? "#131009" : "#fbf9f3");
  }

  function setupTheme() {
    const btn = $("[data-theme-toggle]");
    if (btn) {
      btn.addEventListener("click", () => {
        const dark = document.documentElement.dataset.theme !== "dark";
        if (dark) document.documentElement.dataset.theme = "dark";
        else delete document.documentElement.dataset.theme;
        try {
          localStorage.setItem("theme", dark ? "dark" : "light");
        } catch (e) {}
        syncThemeUI();
      });
    }
    syncThemeUI();
  }

  /* ── 启动 ───────────────────────────────── */

  function boot() {
    setupDrawer();
    setupSearch();
    setupNavFilter();
    setupTheme();
    if ("scrollRestoration" in history) history.scrollRestoration = "manual";
    window.addEventListener("hashchange", route);
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    ensureNav()
      .then(renderNav)
      .catch(() => {
        if (navTree) navTree.innerHTML = '<p class="nav-loading">目录载入失败</p>';
      })
      .then(() => {
        route();
        updateProgress();
      });
  }

  boot();
})();
