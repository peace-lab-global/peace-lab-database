/* ============================================================================
 * Cinelume 影视研究所，片库 / 文档中心 / 术语库
 * 片库与文档数据来自 scripts/build-library.mjs 生成快照，每条可回溯源文件。
 * ============================================================================ */
(function () {
"use strict";

/* ------------------------------------------------------------ 片库 */
RENDER.films = function () {
  var st = FILMS.stats;
  var h = vhead("片库", "Film Library",
    [{ b: "规模", t: st.total + " 部影片" }, { b: "来源", t: "11-片单" }, { b: "用法", t: "点卡片进入单片档案页：元数据、comps 瀑布、带入模拟器" }],
    st.total + " 部影片的结构化片库：可按片名、导演、国家与类型检索，按年代与评分排序。" +
    "每张卡片回链内容库源文件——片库是研究台的数据底座之一。",
    []);

  h += '<div class="stat-cards">' +
    '<div class="card"><h4>影片总数</h4><div class="big">' + st.total + "<small> 部</small></div></div>" +
    '<div class="card"><h4>年代跨度</h4><div class="big">' + st.yMin + "–" + st.yMax + "</div></div>" +
    '<div class="card"><h4>国家/地区</h4><div class="big">' + Object.keys(st.countries).length + "<small> 个</small></div></div>" +
    '<div class="card"><h4>类型标签</h4><div class="big">' + Object.keys(st.genres).length + "<small> 个</small></div></div>" +
    "</div>";

  var decades = Object.keys(st.decades).sort().map(function (d) { return { l: d, v: st.decades[d], c: "s-navy" }; });
  h += '<div class="chart"><h4>年代分布<span class="en">BY DECADE</span></h4>' + barChart({ items: decades, yFmt: function (v) { return v; } }) + "</div>";

  var topG = Object.keys(st.genres).map(function (g) { return { l: g, v: st.genres[g] }; }).sort(function (a, b) { return b.v - a.v; }).slice(0, 10);
  h += '<div class="chart"><h4>类型 Top 10<span class="en">TOP GENRES</span></h4>' + barChart({ horiz: true, items: topG, yFmt: function (v) { return v + " 部"; } }) + "</div>";

  var gSel = Object.keys(st.genres).sort().map(function (g) { return '<option value="' + g + '">' + g + "</option>"; }).join("");
  var cSel = Object.keys(st.countries).sort(function (a, b) { return st.countries[b] - st.countries[a]; }).slice(0, 24).map(function (c) { return '<option value="' + c + '">' + c + "（" + st.countries[c] + "）</option>"; }).join("");
  h += '<h3 class="sec"><span class="no">01</span><span class="t">影片检索</span><span class="en">Search</span></h3>';
  h += '<div class="toolbar"><input class="fbox" id="fQuery" placeholder="片名 / 英文名 / 导演"><select class="fbox" id="fGenre"><option value="all">全部类型</option>' + gSel + "</select>" +
    '<select class="fbox" id="fCountry"><option value="all">全部国家</option>' + cSel + "</select>" +
    '<select class="fbox" id="fSort"><option value="y">按年份</option><option value="db">按豆瓣</option><option value="im">按 IMDB</option></select>' +
    '<div class="sp"></div><span class="mono" id="filmCount" style="font-size:10.5px;color:var(--ink-3)"></span></div>';
  h += '<div class="film-grid" id="filmGrid"></div>';
  return h;
};
function filmList() {
  var q = state.fQuery.trim().toLowerCase();
  var arr = FILMS.list.filter(function (f) {
    if (state.fGenre !== "all" && (f.g || []).indexOf(state.fGenre) < 0) return false;
    if (state.fCountry !== "all" && f.c !== state.fCountry) return false;
    if (q && (f.t + " " + (f.en || "") + " " + (f.d || "")).toLowerCase().indexOf(q) < 0) return false;
    return true;
  });
  var key = state.fSort === "db" ? "db" : (state.fSort === "im" ? "im" : "y");
  arr.sort(function (a, b) { return ((b[key] || 0) - (a[key] || 0)) * state.fDir * -1; });
  if (key === "y") arr.sort(function (a, b) { return (b.y || 0) - (a.y || 0); });
  return arr;
}
function renderFilmGrid() {
  var grid = $("#filmGrid"), cnt = $("#filmCount");
  if (!grid) return;
  var arr = filmList();
  cnt.textContent = "命中 " + arr.length + " / " + FILMS.stats.total + " 部" + (arr.length > 120 ? "（显示前 120）" : "");
  grid.innerHTML = arr.slice(0, 120).map(function (f) {
    return '<div class="film-card" data-film="' + esc(f.id) + '"><div class="y"><span>' + (f.y || "—") + '</span><span class="tt">' + esc(f.t) + "</span></div>" +
      (f.en ? '<div class="en">' + esc(f.en) + "</div>" : "") +
      '<div class="meta">' + esc(f.d || "—") + " · " + esc(f.c || "—") + (f.rt ? " · " + f.rt + "min" : "") +
      (f.db ? ' · <span class="pos">豆' + f.db + "</span>" : "") + (f.im ? " · IMDb " + f.im : "") + "</div>" +
      '<div class="tags">' + (f.g || []).slice(0, 3).map(function (g) { return '<span class="tag">' + esc(g) + "</span>"; }).join("") + "</div></div>";
  }).join("");
}
BIND.films = function () {
  $("#fQuery").addEventListener("input", function () { state.fQuery = this.value; renderFilmGrid(); });
  $("#fGenre").addEventListener("change", function () { state.fGenre = this.value; renderFilmGrid(); });
  $("#fCountry").addEventListener("change", function () { state.fCountry = this.value; renderFilmGrid(); });
  $("#fSort").addEventListener("change", function () { state.fSort = this.value; renderFilmGrid(); });
  $("#filmGrid").addEventListener("click", function (ev) {
    var c = ev.target.closest("[data-film]");
    if (c) openFilm(c.getAttribute("data-film"));
  });
  renderFilmGrid();
};

/* ------------------------------------------------------------ 文档中心 */
RENDER.docs = function () {
  var total = 0; DOCS.cats.forEach(function (c) { total += c.list.length; });
  var h = vhead("文档中心", "Knowledge Base",
    [{ b: "规模", t: DOCS.cats.length + " 个门类 · " + total + " 篇" }, { b: "来源", t: "内容库" }, { b: "深链", t: "#/docs/文档ID" }],
    "内容库的二十个专业门类：从导演、编剧、摄影到发行与理论。核心工艺门类全量内嵌正文，巨型库（影评、视频论文、专题）提供索引与回链。",
    []);
  h += '<div class="doc-layout"><div class="doc-side" id="docSide"><div class="dh">目录 CATALOG</div>' +
    '<a href="#/docs" data-cat="__home">文档总览</a>' +
    DOCS.cats.map(function (c) {
      return '<a href="#/docs/' + encodeURIComponent(c.id) + '" data-cat="' + c.id + '"><span class="n">' + c.id.slice(0, 2) + "</span>" + esc(c.name) + '<span class="n" style="margin:0 0 0 auto">' + c.list.length + "</span></a>";
    }).join("") + "</div>" +
    '<div class="doc-main" id="docMain"></div></div>';
  return h;
};
function docsSync() {
  var main = $("#docMain");
  if (!main) return;
  var p = docHashPath();
  $$("#docSide a").forEach(function (a) { a.classList.toggle("on", a.getAttribute("data-cat") === (p ? (catById(p) ? p : p.split("/")[0]) : "__home")); });
  if (!p) { main.innerHTML = docsHome(); return; }
  var cat = catById(p);
  if (cat) { main.innerHTML = docsCat(cat); return; }
  var found = null, foundCat = null;
  DOCS.cats.forEach(function (c) { c.list.forEach(function (d) { if (d.id === p) { found = d; foundCat = c; } }); });
  if (found) { main.innerHTML = docsDoc(found, foundCat); return; }
  main.innerHTML = docsHome();
}
function catById(id) { return DOCS.cats.filter(function (c) { return c.id === id; })[0] || null; }
function docsHome() {
  var total = 0; DOCS.cats.forEach(function (c) { total += c.list.length; });
  return '<div class="doc-home"><h1>文档总览</h1><p class="note">' + DOCS.cats.length + " 个门类，" + total + " 篇。核心工艺门类全量内嵌正文可离线阅读；三个巨型库提供索引与源文件回链。</p>" +
    '<div class="cat-grid">' + DOCS.cats.map(function (c) {
      return '<div class="cat" data-cat="' + c.id + '"><div class="n">' + c.id.slice(0, 2) + " · " + esc(c.en) + '</div><div class="t">' + esc(c.name) + '</div><div class="m">' + c.list.length + " 篇" + (c.full ? " · 全文内嵌" : " · 索引") + "</div></div>";
    }).join("") + "</div></div>";
}
function docsCat(cat) {
  return '<h1>' + esc(cat.name) + '</h1><div class="doc-src"><span class="mono">' + esc(cat.dir) + "</span><span>" + cat.list.length + " 篇 · " + (cat.full ? "全文内嵌" : "索引 + 源文件回链") + "</span></div>" +
    '<div class="doc-body"><ul>' + cat.list.map(function (d) {
      return '<li><a href="#/docs/' + encodeURIComponent(d.id) + '">' + esc(d.t) + "</a>" + (d.x ? '<span style="color:var(--ink-3)"> — ' + esc(d.x.slice(0, 60)) + "…</span>" : "") + "</li>";
    }).join("") + "</ul></div>";
}
function docsDoc(d, cat) {
  var src = '<div class="doc-src"><span class="mono">' + esc(d.file) + "</span><span>" + (d.n ? d.n + " 字符" : "") + "</span><span>" + (d.c ? "全文内嵌" : "索引条目，正文见源文件") + "</span></div>";
  var body = d.c ? mdToHtml(d.c) : '<div class="callout"><span class="ttl">索引条目</span>' + esc(d.x) + "… 全文见 <b>" + esc(d.file) + "</b></div>";
  return "<h1>" + esc(d.t) + "</h1>" + src + '<div class="doc-body">' + body + "</div>";
}
BIND.docs = function () {
  $("#docSide").addEventListener("click", function (ev) {
    var a = ev.target.closest("a[data-cat]");
    if (a) { ev.preventDefault(); location.hash = a.getAttribute("href").slice(1) === "/docs" ? "#/docs" : a.getAttribute("href"); }
  });
  $("#docMain").addEventListener("click", function (ev) {
    var c = ev.target.closest(".cat[data-cat]");
    if (c) location.hash = "#/docs/" + encodeURIComponent(c.getAttribute("data-cat"));
  });
};

window.docsSync = docsSync; /* app.js 路由在 hash 变化时调用 */

/* 轻量 Markdown 渲染（标题/表格/列表/引用/代码/加粗/斜体/链接），先转义再拼装 */
function mdToHtml(md) {
  var lines = md.split("\n"), out = [], i = 0;
  function inline(s) {
    s = esc(s);
    s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
    s = s.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>");
    s = s.replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<i>$2</i>");
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    return s;
  }
  var sepRe = /^\s*:?-{2,}:?\s*$/;
  while (i < lines.length) {
    var L = lines[i];
    if (/^```/.test(L)) {
      var buf = []; i++;
      while (i < lines.length && !/^```/.test(lines[i])) { buf.push(lines[i]); i++; }
      i++; out.push("<pre><code>" + esc(buf.join("\n")) + "</code></pre>"); continue;
    }
    if (/^\s*\|/.test(L)) {
      var tbl = [];
      while (i < lines.length && /^\s*\|/.test(lines[i])) { tbl.push(lines[i]); i++; }
      var rows = tbl.map(function (r) { return r.replace(/^\s*\|/, "").replace(/\|\s*$/, "").split("|"); });
      var head = rows.shift();
      rows = rows.filter(function (r) { return !r.every(function (c) { return sepRe.test(c); }); });
      out.push('<table class="bt"><thead><tr>' + head.map(function (c) { return "<th>" + inline(c.trim()) + "</th>"; }).join("") + "</tr></thead><tbody>" +
        rows.map(function (r) { return "<tr>" + r.map(function (c) { return "<td>" + inline(c.trim()) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table>");
      continue;
    }
    var m = L.match(/^(#{1,4})\s+(.*)$/);
    if (m) { out.push(m[1].length <= 2 ? "<h2>" + inline(m[2]) + "</h2>" : "<h3>" + inline(m[2]) + "</h3>"); i++; continue; }
    if (/^\s*(-{3,}|={3,}|\*{3,})\s*$/.test(L)) { out.push("<hr>"); i++; continue; }
    if (/^\s*>\s?/.test(L)) {
      var q = [];
      while (i < lines.length && /^\s*>\s?/.test(lines[i])) { q.push(lines[i].replace(/^\s*>\s?/, "")); i++; }
      out.push("<blockquote>" + q.map(inline).join("<br>") + "</blockquote>"); continue;
    }
    if (/^\s*([-*+]|\d+\.)\s+/.test(L)) {
      var ordered = /^\s*\d+\./.test(L), items = [];
      while (i < lines.length && /^\s*([-*+]|\d+\.)\s+/.test(lines[i])) { items.push(lines[i].replace(/^\s*([-*+]|\d+\.)\s+/, "")); i++; }
      out.push((ordered ? "<ol>" : "<ul>") + items.map(function (x) { return "<li>" + inline(x) + "</li>"; }).join("") + (ordered ? "</ol>" : "</ul>")); continue;
    }
    if (!L.trim()) { i++; continue; }
    var para = [];
    while (i < lines.length && lines[i].trim() && !/^(#{1,4}\s|\s*\||\s*>|\s*([-*+]|\d+\.)\s|```)/.test(lines[i])) { para.push(lines[i]); i++; }
    out.push("<p>" + inline(para.join(" ")) + "</p>");
  }
  return out.join("\n");
}

/* ------------------------------------------------------------ 术语库 */
RENDER.glossary = function () {
  var cats = [];
  DB.glossary.forEach(function (g) { if (cats.indexOf(g.cat) < 0) cats.push(g.cat); });
  var h = vhead("术语库", "Glossary",
    [{ b: "规模", t: DB.glossary.length + " 条" }, { b: "用法", t: "正文中的虚线术语可点击" }],
    "影视行业的决策词汇表：窗口期、四象限、P&A、后端分成、分账片……本台正文中出现的虚线术语均可点击弹出释义。",
    []);
  h += '<div class="toolbar"><input class="fbox" id="gQuery" placeholder="搜索术语">' +
    '<div class="seg" id="gSeg"><button class="on" data-c="all">全部</button>' +
    cats.map(function (c) { return '<button data-c="' + c + '">' + c + "</button>"; }).join("") + "</div>" +
    '<div class="sp"></div><span class="mono" id="gCount" style="font-size:10.5px;color:var(--ink-3)"></span></div>';
  h += '<div class="g2" id="glossGrid"></div>';
  return h;
};
function renderGlossList() {
  var grid = $("#glossGrid"), cnt = $("#gCount");
  if (!grid) return;
  var q = state.gQuery.trim().toLowerCase();
  var arr = DB.glossary.filter(function (g) {
    if (state.gCat !== "all" && g.cat !== state.gCat) return false;
    if (q && (g.t + " " + (g.en || "") + " " + g.body).toLowerCase().indexOf(q) < 0) return false;
    return true;
  });
  cnt.textContent = "命中 " + arr.length + " / " + DB.glossary.length + " 条";
  grid.innerHTML = arr.map(function (g) {
    return '<div class="card"><h4><span class="term" data-term="' + esc(g.t) + '">' + esc(g.t) + '</span><span class="en">' + esc(g.en || "") + '</span><span class="tag" style="margin-left:auto">' + esc(g.cat) + "</span></h4><p>" + esc(g.body) + "</p></div>";
  }).join("");
}
BIND.glossary = function () {
  $("#gQuery").addEventListener("input", function () { state.gQuery = this.value; renderGlossList(); });
  $("#gSeg").addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-c]");
    if (!b) return;
    state.gCat = b.getAttribute("data-c");
    $$("#gSeg button").forEach(function (x) { x.classList.toggle("on", x === b); });
    renderGlossList();
  });
  renderGlossList();
};
})();
