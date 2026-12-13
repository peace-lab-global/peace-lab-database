/* ============================================================================
 * Cinelume 影视研究所，应用逻辑
 * hash 路由与 19 视图调度（含公司专页与单片档案页双子路由）；引用角标与页底数据可靠性账本；SVG 图表；全局搜索；
 * 术语弹框；影片模拟器与市场评分的实时重算。零依赖。
 * 视图渲染登记在 RENDER/BIND（声明于 data.js），由各模块文件填入，本文件最后加载。
 * ============================================================================ */
(function () {
"use strict";

/* ------------------------------------------------------------ 基础工具 */
function $(s, el) { return (el || document).querySelector(s); }
function $$(s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); }
function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
function usdM(v) { /* 输入百万美元 */
  if (v == null || isNaN(v)) return "—";
  var a = Math.abs(v), sg = v < 0 ? "-" : "";
  if (a >= 1000) return sg + "$" + (a / 1000).toFixed(a >= 100000 ? 0 : 1) + "B";
  return sg + "$" + Math.round(a * 10) / 10 + "M";
}
function nfmt(v) { return v == null ? "—" : Number(v).toLocaleString("en-US"); }
function pctf(v, d) { return v == null ? "—" : (v * 100).toFixed(d == null ? 1 : d) + "%"; }
function empty(msg) { return '<div class="callout"><span class="ttl">数据待核验</span>' + esc(msg || "本节数据点正在联网核验中，快照完成后自动呈现。") + "</div>"; }
function term(t) { return '<span class="term" data-term="' + esc(t) + '">' + esc(t) + "</span>"; }
function vhead(title, en, notes, lead, chips) {
  var h = '<div class="view-head"><h2>' + esc(title) + '<span class="en">' + esc(en) + "</span></h2>";
  if (notes && notes.length) {
    h += '<div class="v-note">' + notes.map(function (n) { return typeof n === "string" ? esc(n) : "<b>" + esc(n.b) + "</b>" + esc(n.t); }).join("<i>|</i>") + "</div>";
  }
  if (lead) h += '<p class="lead">' + lead + "</p>";
  if (chips && chips.length) h += '<div class="fchips">' + chips.map(function (c) { return '<a class="fchip" target="_blank" rel="noopener" href="' + esc(c.u) + '">' + esc(c.t) + "</a>"; }).join("") + "</div>";
  return h + "</div>";
}

/* ------------------------------------------------------------ 引用与数据可靠性 */
function cite(v, n) {
  var e = ((DB.cites && DB.cites[v]) || [])[n - 1];
  if (!e) return "";
  var lv = e.conf === "high" ? "高" : (e.conf === "medium" ? "中" : "低");
  return '<sup class="cite c-' + e.conf.charAt(0) + '" data-cite="' + v + "-" + n + '" data-jump="prov-' + v + "-" + n + '" title="' + esc(e.t + "，置信度" + lv + "，点击看来源与证明") + '">' + n + "</sup>";
}
function provBlock(v) {
  var list = (DB.cites && DB.cites[v]) || [];
  if (!list.length) return "";
  var items = list.map(function (e, i) {
    var n = i + 1;
    var lv = e.conf === "high" ? "高" : (e.conf === "medium" ? "中" : "低");
    var src = esc(e.src);
    if (e.u) src += ' <a class="u" target="_blank" rel="noopener" href="' + esc(e.u) + '">' + esc(hostOf(e.u)) + "</a>";
    return '<li class="prov-item" id="prov-' + v + "-" + n + '">' +
      '<div class="prov-hd"><span class="no mono">' + (n < 10 ? "0" : "") + n + "</span><b>" + esc(e.t) + "</b>" +
      '<span class="prov-conf c-' + e.conf.charAt(0) + '">置信度 ' + lv + "</span>" +
      '<button class="prov-back" data-cite-back="' + v + "-" + n + '">回正文</button></div>' +
      '<div class="prov-row"><span class="k">来源</span><p>' + src + "</p></div>" +
      '<div class="prov-row"><span class="k">可靠性证明</span><p>' + esc(e.rel) + "</p></div>" +
      '<div class="prov-row"><span class="k">准确度证明</span><p>' + esc(e.acc) + "</p></div></li>";
  }).join("");
  return '<section class="prov" id="prov-' + v + '">' +
    '<h3><span class="no">REF</span><span class="t">数据可靠性</span><span class="en">Sources and Reliability</span></h3>' +
    '<p class="note">本页每个上标数字对应下方一条，点角标跳转，点条目右上回正文即返回。置信度分级：高，官方原文与可复算。中，已交叉核验的估算。低，待校准假设。</p>' +
    '<ol class="prov-list">' + items + "</ol></section>";
}
function hostOf(u) { var m = String(u).match(/^https?:\/\/([^\/]+)/); return m ? m[1] : "来源"; }
function jumpFlash(el) {
  if (!el) return;
  el.scrollIntoView({ behavior: "smooth", block: "center" });
  el.classList.remove("jump"); void el.offsetWidth; el.classList.add("jump");
  setTimeout(function () { el.classList.remove("jump"); }, 1700);
}

/* ------------------------------------------------------------ SVG 图表 */
function legend(items) {
  return '<div class="legend">' + items.map(function (i) { return '<span><i class="' + i.c + '"></i>' + esc(i.t) + "</span>"; }).join("") + "</div>";
}
function lineChart(cfg) {
  var w = 720, h = cfg.h || 250, padL = 52, padB = 30, padT = 16, padR = 12;
  var n = Math.max.apply(null, cfg.data.map(function (d) { return d.pts.length; }));
  var vmax = 0;
  cfg.data.forEach(function (d) { d.pts.forEach(function (p) { if (p[1] > vmax) vmax = p[1]; }); });
  var ymax = Engine.niceMax(vmax * 1.08);
  var iw = w - padL - padR, ih = h - padT - padB;
  function X(i) { return padL + (n <= 1 ? iw / 2 : i * iw / (n - 1)); }
  function Y(v) { return padT + ih - (v / ymax) * ih; }
  var g = "", j;
  for (j = 0; j <= 4; j++) {
    var yv = ymax * j / 4, yy = Y(yv);
    g += '<line class="gridl" x1="' + padL + '" y1="' + yy + '" x2="' + (w - padR) + '" y2="' + yy + '"/>' +
      '<text class="ax" x="' + (padL - 6) + '" y="' + (yy + 3) + '" text-anchor="end">' + (cfg.yFmt ? cfg.yFmt(yv) : Engine.fmtM(yv)) + "</text>";
  }
  var labels = cfg.data[0].pts.map(function (p) { return p[0]; });
  var step = n > 9 ? 2 : 1;
  labels.forEach(function (lb, i2) { if (i2 % step) return; g += '<text class="ax" x="' + X(i2) + '" y="' + (h - 8) + '" text-anchor="middle">' + esc(lb) + "</text>"; });
  cfg.data.forEach(function (d) {
    var pstr = d.pts.map(function (p, i2) { return X(i2) + "," + Y(p[1]); }).join(" ");
    if (d.area) g += '<polygon class="' + d.area + '" points="' + padL + "," + (padT + ih) + " " + pstr + " " + X(d.pts.length - 1) + "," + (padT + ih) + '"/>';
    g += '<polyline class="' + d.color + '"' + (d.dash ? ' stroke-dasharray="5 4"' : "") + ' points="' + pstr + '"/>';
    d.pts.forEach(function (p, i2) {
      g += '<circle cx="' + X(i2) + '" cy="' + Y(p[1]) + '" r="2.4" class="' + d.color.replace("l-", "s-") + '"/>';
      if (cfg.vLabels) g += '<text class="barlbl" x="' + X(i2) + '" y="' + (Y(p[1]) - 6) + '" text-anchor="middle">' + (cfg.yFmt ? cfg.yFmt(p[1]) : Engine.fmtM(p[1])) + "</text>";
    });
  });
  return '<svg viewBox="0 0 ' + w + " " + h + '" role="img">' + g + "</svg>";
}
function barChart(cfg) {
  var items = cfg.items.filter(function (x) { return x.v != null; });
  if (!items.length) return "";
  var w = cfg.w || 720, padL = 52, padT = 18, padR = 12, padB = 30;
  var vmax = Engine.niceMax(Math.max.apply(null, items.map(function (x) { return x.v; })) * 1.1);
  var yf = cfg.yFmt || Engine.fmtM;
  if (cfg.horiz) {
    var ih = 26, H = padT + items.length * ih + 12, iw2 = w - padL - 90, g2 = "";
    items.forEach(function (x, i) {
      var bw = Math.max((x.v / vmax) * iw2, 1.5), y = padT + i * ih;
      g2 += '<rect class="' + (x.c || "s-navy") + '" x="' + padL + '" y="' + y + '" width="' + bw + '" height="' + (ih - 9) + '"/>' +
        '<text class="ax" x="' + (padL - 6) + '" y="' + (y + ih / 2 - 2) + '" text-anchor="end">' + esc(x.l) + "</text>" +
        '<text class="barlbl" x="' + (padL + bw + 6) + '" y="' + (y + ih / 2 - 2) + '">' + yf(x.v) + "</text>";
    });
    return '<svg viewBox="0 0 ' + w + " " + H + '" role="img">' + g2 + "</svg>";
  }
  var h2 = cfg.h || 240, iw = w - padL - padR, ihh = h2 - padT - padB, bw = iw / items.length, g = "";
  for (var j = 0; j <= 4; j++) {
    var yv = vmax * j / 4, yy = padT + ihh - (yv / vmax) * ihh;
    g += '<line class="gridl" x1="' + padL + '" y1="' + yy + '" x2="' + (w - padR) + '" y2="' + yy + '"/>' +
      '<text class="ax" x="' + (padL - 6) + '" y="' + (yy + 3) + '" text-anchor="end">' + yf(yv) + "</text>";
  }
  items.forEach(function (x, i) {
    var bh = (x.v / vmax) * ihh, bx = padL + i * bw + bw * 0.2, bwd = bw * 0.6;
    g += '<rect class="' + (x.c || "s-navy") + '" x="' + bx + '" y="' + (padT + ihh - bh) + '" width="' + bwd + '" height="' + bh + '"/>' +
      '<text class="barlbl" x="' + (bx + bwd / 2) + '" y="' + (padT + ihh - bh - 5) + '" text-anchor="middle">' + yf(x.v) + "</text>" +
      '<text class="ax" x="' + (bx + bwd / 2) + '" y="' + (h2 - 8) + '" text-anchor="middle">' + esc(x.l) + "</text>";
  });
  return '<svg viewBox="0 0 ' + w + " " + h2 + '" role="img">' + g + "</svg>";
}
function waterfallSvg(steps) {
  var w = 780, h = 310, padL = 60, padB = 60, padT = 18, padR = 10;
  var cum = 0, bars = [];
  steps.forEach(function (s) {
    if (s.type === "total") { bars.push({ s: s, from: 0, to: s.v }); cum = s.v; }
    else { var to = cum + s.v; bars.push({ s: s, from: Math.min(cum, to), to: Math.max(cum, to) }); cum = to; }
  });
  var vmax = Engine.niceMax(Math.max.apply(null, bars.map(function (b) { return Math.max(b.to, 0); })) * 1.05);
  var vmin = Math.min(0, Math.min.apply(null, bars.map(function (b) { return Math.min(b.from, 0); })));
  var ihh = h - padT - padB, iw = w - padL - padR, bw = iw / steps.length;
  function Y(v) { return padT + ihh - ((v - vmin) / (vmax - vmin)) * ihh; }
  var g = "", j;
  for (j = 0; j <= 4; j++) {
    var yv = vmin + (vmax - vmin) * j / 4, yy = Y(yv);
    g += '<line class="gridl' + (Math.abs(yv) < 1e-9 ? " zerol" : "") + '" x1="' + padL + '" y1="' + yy + '" x2="' + (w - padR) + '" y2="' + yy + '"/>' +
      '<text class="ax" x="' + (padL - 6) + '" y="' + (yy + 3) + '" text-anchor="end">' + Engine.fmtM(yv) + "</text>";
  }
  bars.forEach(function (b, i2) {
    var cls = b.s.type === "total" ? "s-s4" : (b.s.v >= 0 ? "s-navy" : "s-red");
    var x = padL + i2 * bw + bw * 0.18, bwd = bw * 0.64;
    var y1 = Y(b.to), y2 = Y(b.from);
    g += '<rect class="' + cls + '" x="' + x + '" y="' + y1 + '" width="' + bwd + '" height="' + Math.max(y2 - y1, 1) + '"/>';
    g += '<text class="barlbl" x="' + (x + bwd / 2) + '" y="' + (Math.min(y1, y2) - 4) + '" text-anchor="middle">' + (b.s.v < 0 ? "-" : "") + Engine.fmtM(b.s.v) + "</text>";
    g += '<text class="ax" x="' + (x + bwd / 2) + '" y="' + (h - padB + 14) + '" text-anchor="middle">' + esc(b.s.label.slice(0, 6)) + "</text>";
    if (b.s.label.length > 6) g += '<text class="ax" x="' + (x + bwd / 2) + '" y="' + (h - padB + 25) + '" text-anchor="middle">' + esc(b.s.label.slice(6, 12)) + "</text>";
  });
  g += '<text class="ann" x="' + padL + '" y="' + (h - 6) + '">单位：百万美元（$M）</text>';
  return '<svg viewBox="0 0 ' + w + " " + h + '" role="img">' + g + "</svg>";
}

/* ------------------------------------------------------------ 路由 */
var VIEWS = ["overview", "global", "china", "windows", "calendar", "shows", "studios", "streaming", "talent", "content", "tech", "policy", "redlines", "sim", "score", "slate", "films", "docs", "glossary"];
var NAMES = { overview:"总览", global:"全球票房", china:"中国市场", windows:"发行窗口", calendar:"年度日历", shows:"内容榜", studios:"五大片厂", streaming:"流媒体", talent:"人才与经纪", content:"内容经济学", tech:"技术前沿", policy:"政策与监管", redlines:"风险与红线", sim:"影片模拟器", score:"市场评分", slate:"组合决策器", films:"片库", docs:"文档中心", glossary:"术语库" };

var state = {
  view: "overview",
  fQuery: "", fGenre: "all", fCountry: "all", fSort: "y", fDir: -1,
  docQuery: "", sim: null, scoreW: null, slate: null,
  gQuery: "", gCat: "all",
  srList: [], srSel: -1, param: ""
};

function currentRoute() {
  var hh = (location.hash || "").replace(/^#\/?/, "").split("/")[0];
  return VIEWS.indexOf(hh) >= 0 ? hh : "overview";
}
function docHashPath() {
  var raw = (location.hash || "").replace(/^#\/?/, "");
  if (raw.indexOf("docs/") !== 0) return "";
  var rest = raw.slice(5);
  try { return decodeURIComponent(rest); } catch (e) { return rest; }
}
function hashParam() {
  var raw = (location.hash || "").replace(/^#\/?/, "");
  var i = raw.indexOf("/");
  if (i < 0) return "";
  var rest = raw.slice(i + 1);
  try { return decodeURIComponent(rest); } catch (e) { return rest; }
}
function syncRoute(v) {
  $("#crumbNow").textContent = NAMES[v];
  document.title = NAMES[v] + "，Cinelume 影视研究所";
  $$("#nav a").forEach(function (a) { a.classList.toggle("on", a.getAttribute("data-v") === v); });
}
function route() {
  var v = currentRoute();
  var param = hashParam();
  state.view = v;
  state.param = param;
  $$(".view").forEach(function (x) { x.classList.remove("on"); });
  var box = $("#v-" + v);
  box.classList.add("on");
  if (v === "docs") param = "";
  var mode = null;
  if (param && v === "studios" && DB.dossiers && DB.dossiers[param]) mode = "dossier";
  else if (param && v === "films") mode = "film";
  var token = mode ? mode + ":" + param : "1";
  if (box.getAttribute("data-rendered") !== token) {
    var html, provKey = v, bindKey = v;
    if (mode === "dossier") { html = RENDER.dossier(param); provKey = "studios"; bindKey = null; }
    else if (mode === "film") { html = RENDER.filmPage(param); provKey = "film"; bindKey = "filmPage"; }
    else { html = RENDER[v] ? RENDER[v]() : ""; }
    box.innerHTML = html + provBlock(provKey);
    box.setAttribute("data-rendered", token);
    if (bindKey && BIND[bindKey]) BIND[bindKey](box);
  }
  if (v === "docs") docsSync();
  if (v === "sim") simLive();
  if (v === "score") scoreLive();
  if (v === "slate") slateLive();
  syncRoute(v);
  closeSearch();
}

/* ------------------------------------------------------------ 总览 */
RENDER.overview = function () {
  var gl = DB.global.series;
  var glActual = gl.filter(function (s) { return !s.e; });
  var gLast = glActual.length ? glActual[glActual.length - 1] : null;
  var cFull = DB.china.series.filter(function (s) { return !s.ytd; });
  var cLast = cFull.length ? cFull[cFull.length - 1] : null;
  var top = DB.global.top;
  var naRow = null; gl.forEach(function (r) { if (r.na != null) naRow = r; });
  var h = vhead("影视全行业研究所", "Film & TV Industry Research",
    [{ b: "快照", t: DB.meta.asOf }, { b: "口径", t: "全球 + 中国双线" }, { b: "标准", t: "每个数字带来源与置信度" }],
    "一份从研究部印刷出来的行业研报：市场在哪里、钱怎么流、谁能活、风险在哪。全球格局与中国市场互为对照，" +
    "研究结论指向决策——上文每个上标角标都可在页底追到来源、可靠性证明与准确度证明。",
    [{ t: "国家电影局", u: "https://www.chinafilm.gov.cn/" }, { t: "Gower Street Analytics", u: "https://www.gowerstreet.com/" }, { t: "Nielsen", u: "https://www.nielsen.com/" }]);

  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">全球票房 · 最新全年</div><div class="v">' + (gLast ? usdM(gLast.total * 1000) : "—") + "<small>USD</small></div>" +
    '<div class="f">' + (gLast ? esc(gLast.y + " 年" + (gLast.note ? "，" + gLast.note : "")) + cite("overview", 1) : "核验中") + "</div></div>" +
    '<div class="kpi"><div class="k">中国票房 · 最新全年</div><div class="v">' + (cLast ? "¥" + cLast.total : "—") + "<small>亿</small></div>" +
    '<div class="f">' + (cLast ? esc(cLast.y + " 年，观影 " + cLast.attendance + " 亿人次") + cite("overview", 2) : "核验中") + "</div></div>" +
    '<div class="kpi"><div class="k">全球年度冠军</div><div class="v" style="font-size:19px">' + (top ? esc(top.t) : "—") + "</div>" +
    '<div class="f">' + (top ? esc((top.y || "") + " " + usdM(top.gross) + " 票房") : "核验中") + "</div></div>" +
    '<div class="kpi"><div class="k">北美票房 · 最新全年</div><div class="v">' + (naRow ? usdM(naRow.na * 1000) : "—") + "</div>" +
    '<div class="f">' + (naRow ? esc(naRow.y + " 年") + cite("overview", 3) : "核验中") + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">研究版图</span><span class="en">Research Map</span></h3>';
  h += '<div class="rmap">' +
    rmap("Ⅰ", "市场研究", "MARKET", "票房在哪里：全球序列、中国双轨、窗口与院线经济。",
      [["#/global", "全球票房"], ["#/china", "中国市场"], ["#/windows", "发行窗口"], ["#/calendar", "年度日历"], ["#/shows", "内容榜"]]) +
    rmap("Ⅱ", "公司研究", "COMPANIES", "钱在谁手里：五大片厂财报、流媒体盈利地图、人才与经纪体系。",
      [["#/studios", "五大片厂"], ["#/streaming", "流媒体"], ["#/talent", "人才经纪"]]) +
    rmap("Ⅲ", "产业纵深", "INDUSTRY DEPTH", "游戏怎么玩：内容经济学与绿光、技术前沿、政策激励、风险红线。",
      [["#/content", "内容经济学"], ["#/tech", "技术前沿"], ["#/policy", "政策监管"], ["#/redlines", "风险红线"]]) +
    rmap("Ⅳ", "决策与知识", "DECISION & LIBRARY", "怎么落子：影片分账瀑布模拟器、市场评分引擎、片库与知识库。",
      [["#/sim", "影片模拟器"], ["#/score", "市场评分"], ["#/slate", "组合决策器"], ["#/films", "片库"], ["#/docs", "文档中心"], ["#/glossary", "术语库"]]) +
    "</div>";

  if (DB.overview.points.length) {
    h += '<h3 class="sec"><span class="no">02</span><span class="t">CEO 要点</span><span class="en">Key Takeaways</span></h3>';
    h += '<div class="g2">' + DB.overview.points.map(function (p, i) {
      return '<div class="card' + (i === 0 ? " gold" : "") + '"><h4>' + esc(p.t) + "</h4><p>" + p.p + "</p></div>";
    }).join("") + "</div>";
  }
  if (DB.overview.events.length) {
    h += '<h3 class="sec"><span class="no">03</span><span class="t">年度大事记</span><span class="en">Timeline</span></h3>';
    h += '<div class="tline">' + DB.overview.events.map(function (e) {
      return '<div class="ev' + (e.red ? " red" : "") + '"><div class="d">' + esc(e.d) + '</div><div class="t">' + esc(e.t) + "</div><p>" + e.p + "</p></div>";
    }).join("") + "</div>";
  }
  h += '<div class="callout"><span class="ttl">方法论</span>本台数据分三级置信度：高 = 官方原文与可复算；中 = 已交叉核验的估算；低 = 待校准假设。' +
    "查证不到的数字宁可标注不编造。模拟器与评分引擎为确定性重算：同输入必同输出，参数见 data.js 模型段。</div>";
  return h;
};
function rmap(num, t, en, p, links) {
  return '<div class="r"><div class="num">' + num + '</div><h4>' + esc(t) + '<span class="en">' + esc(en) + "</span></h4><p>" + esc(p) + '</p><div class="links">' +
    links.map(function (l) { return '<a href="' + l[0] + '">' + esc(l[1]) + "</a>"; }).join("") + "</div></div>";
}

/* ------------------------------------------------------------ 影片模拟器 */
RENDER.sim = function () {
  if (!state.sim) state.sim = Object.assign({}, DB.model.presets[1]);
  var m = DB.model.film;
  var h = vhead("影片模拟器", "Film P&L Simulator",
    [{ b: "引擎", t: "确定性重算，同输入必同输出" }, { b: "单位", t: "百万美元" }, { b: "模型", t: "分账瀑布 v1" }],
    "调预算、宣发与三个市场收入，看一部影片从总收回到净利润的完整瀑布：租金率、参与方池与经验法则为行业常规模型参数，" +
    "可回溯至引用账本。预设档取自各类型影片的典型量级。",
    null);
  h += '<div class="deck-box"><div class="dk-head"><h4>分账瀑布 · LIVE RECALC</h4><span class="live">LIVE RECALC</span>' +
    '<span class="note">租金率 北美 ' + pctf(m.rentalDom, 0) + " / 海外 " + pctf(m.rentalIntl, 0) + " · 参与方池 " + pctf(m.pool, 0) + " · 经验法则 " + m.rule2 + '×</span></div>' +
    '<div class="deck-grid"><div class="deck-ctrl"><h5>预设档</h5><div id="simPresets">' +
    DB.model.presets.map(function (p) { return '<button class="btn" data-preset="' + p.id + '">' + esc(p.n) + "</button>"; }).join(" ") +
    '</div><h5>投入</h5>' +
    slider("sBudget", "制作预算", 5, 400, 5, state.sim.budget, function (v) { return "$" + v + "M"; }) +
    slider("sPna", "宣发 P&A", 0, 250, 5, state.sim.pna, function (v) { return "$" + v + "M"; }) +
    slider("sRebate", "税务激励返还率", 0, 45, 1, Math.round(state.sim.rebate * 100), function (v) { return v + "%"; }) +
    '<h5>收入侧</h5>' +
    slider("sDom", "北美票房", 0, 1000, 10, state.sim.dom, function (v) { return usdM(v); }) +
    slider("sIntl", "海外票房", 0, 1500, 10, state.sim.intl, function (v) { return usdM(v); }) +
    slider("sHome", "家庭娱乐与数字", 0, 250, 5, state.sim.home, function (v) { return usdM(v); }) +
    slider("sLic", "流媒体与电视授权", 0, 350, 5, state.sim.lic, function (v) { return usdM(v); }) +
    '<h5>操作</h5><button class="btn" id="simReset">恢复当前预设</button>' +
    '</div><div class="deck-out">' + simOutHtml() + "</div></div></div>" +
    '<p class="note">模型：片方租金 = 北美票房 × ' + pctf(m.rentalDom, 0) + " + 海外票房 × " + pctf(m.rentalIntl, 0) +
    "；总成本 = 预算 + 宣发 + " + pctf(m.overhead, 0) + " 管理利息；激励返还按预算计提；参与方在现金盈亏平衡后分享净利润池的 " + pctf(m.pool, 0) +
    "；票房回本经验法则 = 总收入 ≥ " + m.rule2 + "× 总成本。" + cite("sim", 1) + cite("sim", 2) + "</p>";
  return h;
};
function slider(id, label, min, max, step, val, fmt) {
  return '<div class="slider-row"><label>' + esc(label) + '<b id="' + id + 'V">' + fmt(val) + "</b></label>" +
    '<input type="range" id="' + id + '" min="' + min + '" max="' + max + '" step="' + step + '" value="' + val + '"></div>';
}
function simCompute() {
  var s = state.sim;
  return Engine.filmWaterfall({ budget: s.budget, pna: s.pna, dom: s.dom, intl: s.intl, home: s.home, lic: s.lic, rebate: s.rebate }, DB.model.film);
}
function simOutHtml() {
  var r = simCompute();
  var steps = Engine.waterfallSteps(r);
  var k = '<div class="kpis" id="simKpis">' +
    kpiD("总收入", usdM(r.revenue), "票房租金 + 家庭 + 授权") +
    kpiD("总成本", usdM(r.totalCost), "预算 + 宣发 + 管理利息") +
    kpiD("净利润", '<span class="' + (r.net >= 0 ? "pos" : "neg") + '">' + usdM(r.net) + "</span>", "净利率 " + pctf(r.margin, 1)) +
    kpiD("回本倍数", (r.multiple || 0).toFixed(2) + "×", r.ruleOfThumb ? "过 " + DB.model.film.rule2 + "× 经验线" : "未过 " + DB.model.film.rule2 + "× 经验线") +
    "</div>";
  var chart = '<div class="chart" style="background:transparent;border-color:var(--deck-line);border-top-color:var(--deck-gold)"><h4 style="color:#fff">瀑布图<span class="cap" style="color:var(--deck-ink-2)">WATERFALL</span></h4>' + waterfallSvg(steps) + "</div>";
  var rows = steps.map(function (s) {
    return "<tr><td>" + esc(s.label) + '</td><td class="n ' + (s.v < 0 ? "neg" : "") + '">' + (s.v < 0 ? "-" : "") + usdM(s.v) + "</td></tr>";
  }).join("");
  var tbl = '<table class="bt" style="margin-top:12px"><thead><tr><th>科目</th><th class="n">金额</th></tr></thead><tbody>' + rows + "</tbody></table>";
  var call;
  if (r.net > 0 && r.ruleOfThumb) {
    call = '<div class="callout"><span class="ttl">判定：回本并盈利</span>总收入超过现金盈亏平衡点 ' + usdM(r.cashBE) +
      "，也越过 " + DB.model.film.rule2 + "× 经验线。净利润含参与方分成 " + usdM(r.participants) + "。</div>";
  } else if (r.net > 0) {
    call = '<div class="callout"><span class="ttl">判定：账面回本，未过经验线</span>收入覆盖成本，但未达票房回本经验法则（总收入 ≥ ' +
      DB.model.film.rule2 + "× 总成本）。影院窗口的营销与后续授权价值需另行评估。</div>";
  } else {
    call = '<div class="callout"><span class="ttl">判定：未回本</span>距现金盈亏平衡还差 ' + usdM(r.cashBE - r.revenue) +
      "。保持其他项不变，北美票房需达 " + usdM(r.needDom) + "（当前 " + usdM(r.inp.dom) + "）。</div>";
  }
  return k + chart + tbl + call;
}
function kpiD(k, v, f) { return '<div class="kpi"><div class="k">' + k + '</div><div class="v">' + v + '</div><div class="f">' + f + "</div></div>"; }
function simLive() {
  var out = $("#v-sim .deck-out");
  if (out) out.innerHTML = simOutHtml();
}
BIND.sim = function () {
  var box = $("#v-sim");
  function sync(id, key, fmt, scale) {
    var el = $("#" + id, box);
    el.addEventListener("input", function () {
      var v = parseFloat(el.value);
      state.sim[key] = scale ? v / 100 : v;
      $("#" + id + "V", box).textContent = fmt(v);
      simLive();
    });
  }
  sync("sBudget", "budget", function (v) { return "$" + v + "M"; });
  sync("sPna", "pna", function (v) { return "$" + v + "M"; });
  sync("sRebate", "rebate", function (v) { return v + "%"; }, true);
  sync("sDom", "dom", usdM);
  sync("sIntl", "intl", usdM);
  sync("sHome", "home", usdM);
  sync("sLic", "lic", usdM);
  box.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-preset]");
    if (b) {
      var p = DB.model.presets.filter(function (x) { return x.id === b.getAttribute("data-preset"); })[0];
      if (p) applyPreset(p);
      return;
    }
    if (ev.target.id === "simReset") {
      var cur = DB.model.presets.filter(function (x) { return x.id === state.sim._preset; })[0] || DB.model.presets[1];
      applyPreset(cur);
    }
  });
  markPreset(state.sim._preset || "mid");
};
function applyPreset(p) {
  state.sim = Object.assign({ _preset: p.id }, p);
  ["sBudget", "sPna", "sDom", "sIntl", "sHome", "sLic"].forEach(function (id, i) {
    var el = $("#" + id); var key = ["budget", "pna", "dom", "intl", "home", "lic"][i];
    if (el) { el.value = state.sim[key]; $("#" + id + "V").textContent = (id === "sBudget" || id === "sPna") ? "$" + state.sim[key] + "M" : usdM(state.sim[key]); }
  });
  var rb = $("#sRebate"); if (rb) { rb.value = Math.round(state.sim.rebate * 100); $("#sRebateV").textContent = Math.round(state.sim.rebate * 100) + "%"; }
  markPreset(p.id);
  simLive();
}
function markPreset(id) {
  $$("#v-sim [data-preset]").forEach(function (b) { b.classList.toggle("sel", b.getAttribute("data-preset") === id); });
}

/* ------------------------------------------------------------ 市场评分 */
RENDER.score = function () {
  if (!state.scoreW) state.scoreW = Object.assign({}, DB.model.scoreWeights);
  var dl = DB.model.dimLabels;
  var h = vhead("市场评分", "Territory Scoring",
    [{ b: "引擎", t: "加权确定性评分" }, { b: "维度", t: "需求 / 增速 / 激励 / 可入性 / 可沉淀" }, { b: "输出", t: "T1 T2 T3 分层" }],
    "对发行与合拍的目标市场逐一打分：需求看体量，增速看趋势，激励看返还费率，可入性看配额与审查摩擦，可沉淀看回收与账期。" +
    "权重可调，评分即时重算；维度分值与依据逐条见引用。",
    []);
  h += '<div class="deck-box"><div class="dk-head"><h4>评分引擎 · 权重可调</h4><span class="live">LIVE RECALC</span><span class="note">各维 1-5 分，权重归一化后加权</span></div>' +
    '<div class="deck-grid"><div class="deck-ctrl"><h5>维度权重（%）</h5>';
  Object.keys(dl).forEach(function (k) {
    h += slider("w_" + k, dl[k], 0, 40, 1, Math.round(state.scoreW[k] * 100), function (v) { return v + "%"; });
  });
  h += '<h5>操作</h5><button class="btn" id="wReset">恢复默认权重</button></div><div class="deck-out">' + scoreOutHtml() + "</div></div></div>";
  h += '<p class="note">分值依据：需求与增速来自年度票房序列与区域结构；激励来自各国 film commission 现行费率；可入性来自配额、审查与发行准入；可沉淀来自分账比例、账期与版权保护。' + cite("score", 1) + "</p>";
  return h;
};
function scoreCls(s) {
  return s >= 4 ? "b5" : (s >= 3.6 ? "b4" : (s >= 3.0 ? "b3" : (s >= 2.4 ? "b2" : "b1")));
}
function scoreOutHtml() {
  if (!DB.territories.length) return empty("市场评分版图待五路数据核验完成后呈现。");
  var dl = DB.model.dimLabels;
  var rows = DB.territories.map(function (t) {
    var s = Engine.scoreTerritory(t.dims, state.scoreW);
    return { t: t, s: s };
  }).sort(function (a, b) { return b.s.total - a.s.total; });
  var trs = rows.map(function (r) {
    var dims = Object.keys(dl).map(function (k) { return '<span class="dim s' + r.t.dims[k] + '" title="' + esc(dl[k]) + " " + r.t.dims[k] + '">' + r.t.dims[k] + "</span>"; }).join("");
    return '<tr><td class="serif">' + esc(r.t.name) + '</td><td><div class="dims">' + dims + '</div></td>' +
      '<td class="n"><span class="score-badge ' + scoreCls(r.s.total) + '">' + r.s.total.toFixed(2) + '</span></td>' +
      '<td class="c"><span class="tag ' + (r.s.tier === 1 ? "navy" : (r.s.tier === 3 ? "" : "gold")) + '">T' + r.s.tier + '</span></td>' +
      "<td>" + r.t.note + "</td></tr>";
  }).join("");
  var chart = '<div class="chart" style="background:transparent;border-color:var(--deck-line);border-top-color:var(--deck-gold)"><h4 style="color:#fff">总分排序<span class="cap" style="color:var(--deck-ink-2)">RANKED</span></h4>' +
    barChart({ horiz: true, items: rows.map(function (r) { return { l: r.t.name, v: r.s.total, c: r.s.tier === 1 ? "s-gold" : "s-s3" }; }), yFmt: function (v) { return v.toFixed(1); } }) + "</div>";
  return chart + '<table class="bt" style="margin-top:12px"><thead><tr><th>市场</th><th>维度分（需求/增速/激励/可入/沉淀）</th><th class="n">总分</th><th class="c">层级</th><th>依据备注</th></tr></thead><tbody>' + trs + "</tbody></table>";
}
function scoreLive() {
  var out = $("#v-score .deck-out");
  if (out) out.innerHTML = scoreOutHtml();
}
BIND.score = function () {
  var box = $("#v-score");
  Object.keys(DB.model.dimLabels).forEach(function (k) {
    var el = $("#w_" + k, box);
    el.addEventListener("input", function () {
      var v = parseFloat(el.value);
      state.scoreW[k] = v / 100;
      $("#w_" + k + "V", box).textContent = v + "%";
      scoreLive();
    });
  });
  $("#wReset", box).addEventListener("click", function () {
    state.scoreW = Object.assign({}, DB.model.scoreWeights);
    Object.keys(DB.model.dimLabels).forEach(function (k) {
      var v = Math.round(state.scoreW[k] * 100);
      $("#w_" + k).value = v; $("#w_" + k + "V").textContent = v + "%";
    });
    scoreLive();
  });
};

/* ------------------------------------------------------------ 全局搜索 */
function buildSearchIndex() {
  var ix = [];
  VIEWS.slice(1).forEach(function (v) {
    ix.push({ type: "视图", t: NAMES[v], sub: "", go: "#/" + v });
  });
  (FILMS.list || []).forEach(function (f) {
    ix.push({ type: "影片", t: f.t + (f.en ? " " + f.en : ""), sub: [f.y, f.c, (f.g || [])[0]].filter(Boolean).join(" · "), go: "#/films/" + encodeURIComponent(f.id) });
  });
  (DB.glossary || []).forEach(function (g) {
    ix.push({ type: "术语", t: g.t, sub: g.en, go: "#/glossary", term: g.t });
  });
  ((DOCS && DOCS.cats) || []).forEach(function (c) {
    c.list.forEach(function (d) {
      ix.push({ type: "文档", t: d.t, sub: c.name, go: "#/docs/" + encodeURIComponent(d.id) });
    });
  });
  return ix;
}
var SRIX = [];
function closeSearch() { $("#srPop").classList.remove("open"); state.srSel = -1; }
function runSearch(q) {
  q = q.trim().toLowerCase();
  var pop = $("#srPop");
  if (!q) { closeSearch(); return; }
  state.srList = SRIX.filter(function (x) { return x.t.toLowerCase().indexOf(q) >= 0; }).slice(0, 12);
  if (!state.srList.length) {
    pop.innerHTML = '<div class="sr-empty">没有匹配的影片、术语、文档或视图。</div>';
  } else {
    pop.innerHTML = state.srList.map(function (x, i) {
      var idx = x.t.toLowerCase().indexOf(q);
      var t = esc(x.t.slice(0, idx)) + "<em>" + esc(x.t.slice(idx, idx + q.length)) + "</em>" + esc(x.t.slice(idx + q.length));
      return '<div class="sr-item' + (i === 0 ? " hl" : "") + '" data-i="' + i + '"><div class="k">' + t + '</div><div class="m"><span>' + esc(x.type) + "</span>" + (x.sub ? '<span>' + esc(x.sub) + "</span>" : "") + "</div></div>";
    }).join("");
  }
  state.srSel = -1;
  pop.classList.add("open");
}
function pickSearch(i) {
  var x = state.srList[i];
  if (!x) return;
  if (x.term) { openTerm(x.term); closeSearch(); return; }
  if (location.hash === x.go) route(); else location.hash = x.go;
  closeSearch();
}
BIND.search = function () {
  var input = $("#gSearch"), pop = $("#srPop");
  input.addEventListener("input", function () { runSearch(input.value); });
  input.addEventListener("focus", function () { if (input.value.trim()) runSearch(input.value); });
  input.addEventListener("keydown", function (ev) {
    if (!pop.classList.contains("open")) return;
    if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
      ev.preventDefault();
      state.srSel = Math.min(state.srList.length - 1, Math.max(0, state.srSel + (ev.key === "ArrowDown" ? 1 : -1)));
      $$(".sr-item", pop).forEach(function (n, i) { n.classList.toggle("hl", i === state.srSel); });
    } else if (ev.key === "Enter") {
      pickSearch(state.srSel >= 0 ? state.srSel : 0);
    } else if (ev.key === "Escape") closeSearch();
  });
  pop.addEventListener("mousedown", function (ev) {
    var it = ev.target.closest(".sr-item");
    if (it) { ev.preventDefault(); pickSearch(parseInt(it.getAttribute("data-i"))); }
  });
  document.addEventListener("click", function (ev) {
    if (!ev.target.closest(".tb-search")) closeSearch();
  });
};

/* ------------------------------------------------------------ 弹框：术语与影片 */
var glossLayer = null;
function openModal(title, cat, bodyHtml) {
  glossLayer = glossLayer || $("#glossLayer");
  $("#gTitle").textContent = title;
  $("#gCat").textContent = cat;
  $("#gBody").innerHTML = bodyHtml;
  glossLayer.classList.add("open");
}
function closeModal() { if (glossLayer) glossLayer.classList.remove("open"); }
function openTerm(t) {
  var g = (DB.glossary || []).filter(function (x) { return x.t === t; })[0];
  if (!g) return false;
  openModal(g.t, g.cat, '<div class="g-en">' + esc(g.en || "") + "</div><p>" + esc(g.body) + "</p>");
  return true;
}
function openFilm(id) {
  var f = (FILMS.list || []).filter(function (x) { return x.id === id; })[0];
  if (!f) return;
  location.hash = "#/films/" + encodeURIComponent(id);
}

/* ------------------------------------------------------------ 全局事件 */
function bindGlobal() {
  document.addEventListener("click", function (ev) {
    var t = ev.target.closest("sup.cite");
    if (t) { jumpFlash(document.getElementById(t.getAttribute("data-jump"))); return; }
    var b = ev.target.closest("[data-cite-back]");
    if (b) { jumpFlash($('sup.cite[data-cite="' + b.getAttribute("data-cite-back") + '"]')); return; }
    var tm = ev.target.closest(".term");
    if (tm) { openTerm(tm.getAttribute("data-term")); return; }
    if (ev.target.closest("#gClose") || ev.target === glossLayer) closeModal();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") closeModal();
    var tag = document.activeElement ? document.activeElement.tagName : "";
    if (ev.key === "/" && !/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) { ev.preventDefault(); $("#gSearch").focus(); }
  });
  BIND.search();
  window.addEventListener("hashchange", route);
  function clock() {
    var d = new Date();
    $("#tbClock").textContent = d.getFullYear() + "/" + String(d.getMonth() + 1).padStart(2, "0") + "/" + String(d.getDate()).padStart(2, "0") + " " + String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0");
  }
  clock(); setInterval(clock, 30000);
}

/* ------------------------------------------------------------ 跨模块共享 */
/* 视图模块文件（china/views/libviews）在渲染期调用这些助手；发布到全局供其按裸名解析 */
window.esc = esc; window.usdM = usdM; window.nfmt = nfmt; window.pctf = pctf;
window.empty = empty; window.term = term; window.vhead = vhead; window.cite = cite;
window.legend = legend; window.lineChart = lineChart; window.barChart = barChart;
window.state = state; window.openFilm = openFilm;
window.$ = $; window.$$ = $$; window.docHashPath = docHashPath;
window.waterfallSvg = waterfallSvg; window.slider = slider; window.applyPreset = applyPreset;

/* ------------------------------------------------------------ 启动 */
function init() {
  $("#sbAsOf").textContent = DB.meta.asOf;
  $("#footAsOf").textContent = DB.meta.asOf;
  $("#sbAnchor").textContent = "全球+中国双线 · " + ((FILMS.stats && FILMS.stats.total) || 0) + " 部片库";
  $("#navFilmCnt").textContent = ((FILMS.stats && FILMS.stats.total) || 0) + " 部";
  var docN = 0; (DOCS.cats || []).forEach(function (c) { docN += c.list.length; });
  $("#navDocCnt").textContent = docN + " 篇";
  $("#navGlossCnt").textContent = (DB.glossary || []).length + " 条";
  SRIX = buildSearchIndex();
  bindGlobal();
  if (!location.hash) location.hash = "#/overview";
  route();
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
else init();
})();
