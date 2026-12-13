/* ============================================================================
 * Cinelume 影视研究所 · V2 视图模块
 * 公司专页（#/studios/<key>）、单片档案页（#/films/<id>）、年度日历、内容榜、组合决策器。
 * 引用角标一律走 cites.js 台账：dossier→studios，filmPage→film，calendar→calendar，
 * shows→shows，slate→slate。数字只用台账已核验项，缺口写「未核验」，不编造。
 * ============================================================================ */
(function () {
"use strict";

/* ct 支持数字或空格并列字符串（"9 10"） */
function citeN(v, spec) {
  if (spec == null || spec === "") return "";
  return String(spec).split(" ").filter(Boolean).map(function (n) { return cite(v, parseInt(n)); }).join("");
}
function kpiH(k, v, f, dark) {
  return '<div class="kpi' + (dark ? " dark" : "") + '"><div class="k">' + k + '</div><div class="v">' + v + '</div><div class="f">' + f + "</div></div>";
}

/* ------------------------------------------------------------ 公司专页 */
var DOSSIER_ORDER = ["disney", "comcast", "wbd", "paramount", "sony"];
var DOSSIER_SHORT = { disney: "Disney", comcast: "环球", wbd: "WBD", paramount: "Paramount", sony: "Sony" };

RENDER.dossier = function (key) {
  var d = DB.dossiers[key];
  if (!d) return "";
  var h = vhead(d.n, d.en,
    [{ b: "口径", t: d.asOf }, { b: "上市", t: d.ticker }, { b: "引用", t: "全部数字指向片厂台账" }],
    d.tagline, []);

  h += '<div class="kpis">' + d.kpis.map(function (k, i) {
    return kpiH(esc(k.k), esc(k.v), esc(k.f) + citeN("studios", k.ct), i === 0);
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">收入结构</span><span class="en">Segments</span></h3>';
  h += '<table class="bt"><thead><tr><th>业务板块</th><th class="n">收入</th><th class="n">经营利润</th><th>备注</th></tr></thead><tbody>' +
    d.segments.map(function (s) {
      return "<tr><td class=\"serif\">" + esc(s.n) + "</td>" +
        '<td class="n mono">' + esc(s.rev) + citeN("studios", s.ct) + "</td>" +
        '<td class="n mono">' + esc(s.oi) + "</td>" +
        "<td>" + esc(s.note) + "</td></tr>";
    }).join("") + "</tbody></table>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">战略时间线</span><span class="en">Timeline</span></h3>';
  h += '<div class="tline">' + d.timeline.map(function (e) {
    return '<div class="ev' + (e.red ? " red" : "") + '"><div class="d">' + esc(e.d) + '</div><div class="t">' + esc(e.t) + "</div><p>" + esc(e.p) + citeN("studios", e.ct) + "</p></div>";
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">片单与阵地</span><span class="en">Slate & Streaming</span></h3>';
  h += '<div class="g2">' +
    '<div class="card"><h4>片单逻辑<span class="en">SLATE</span></h4><p>' + esc(d.slate.p) + citeN("studios", d.slate.ct) + "</p></div>" +
    '<div class="card gold"><h4>流媒体阵地<span class="en">STREAMING</span></h4><p>' + esc(d.streaming.p) + citeN("studios", d.streaming.ct) + "</p></div></div>";

  h += '<div class="callout"><span class="ttl">' + esc(d.outlook.t) + "</span>" + esc(d.outlook.p) + "</div>";

  var i = DOSSIER_ORDER.indexOf(key);
  var prev = DOSSIER_ORDER[(i + DOSSIER_ORDER.length - 1) % DOSSIER_ORDER.length];
  var next = DOSSIER_ORDER[(i + 1) % DOSSIER_ORDER.length];
  h += '<div class="fchips" style="margin-top:18px">' +
    '<a class="fchip" href="#/studios">← 返回五大片厂</a>' +
    '<a class="fchip" href="#/sim">片单结构带入模拟器</a>' +
    '<a class="fchip" href="#/streaming">流媒体经济学</a>' +
    '<a class="fchip" href="#/films">片库</a>' +
    '<a class="fchip" href="#/studios/' + prev + '">← ' + esc(DOSSIER_SHORT[prev]) + "</a>" +
    '<a class="fchip" href="#/studios/' + next + '">' + esc(DOSSIER_SHORT[next]) + " →</a></div>";
  return h;
};

/* ------------------------------------------------------------ 单片档案页 */
function compPreset(f) {
  var g = (f.g || []).join(" ");
  function pick(id) { return DB.model.presets.filter(function (p) { return p.id === id; })[0]; }
  if (/动画/.test(g)) return pick("animation");
  if (/恐怖|惊悚/.test(g)) return pick("horror");
  if (/动作|科幻|冒险|奇幻|灾难/.test(g)) return pick("tentpole");
  if ((f.c || "").indexOf("中") >= 0) return pick("cn");
  return pick("mid");
}

RENDER.filmPage = function (id) {
  var f = (FILMS.list || []).filter(function (x) { return x.id === id; })[0];
  if (!f) return vhead("单片档案", "Film Dossier", [], "", []) + empty("片库中没有这部影片（id：" + id + "）。");

  var lead = f.s ? "<b>剧情</b> " + esc(String(f.s).replace(/\s+/g, " ").slice(0, 150)) + (String(f.s).length > 150 ? "…" : "") + citeN("film", 1) : citeN("film", 1);
  var h = vhead("《" + f.t + "》", f.en || "",
    [{ b: "年份", t: (f.y || "—") + " · " + (f.c || "—") }, { b: "片长", t: f.rt ? f.rt + " 分钟" : "未核验" }, { b: "溯源", t: "内容库片库快照" }],
    lead, []);

  var meta = [
    ["导演", f.d], ["国家·地区", f.c], ["类型", (f.g || []).join(" / ")], ["年份", f.y],
    ["片长", f.rt ? f.rt + " 分钟" : null], ["豆瓣", f.db], ["IMDb", f.im]
  ].filter(function (r) { return r[1] != null && r[1] !== ""; });
  h += '<table class="bt"><tbody>' + meta.map(function (r) {
    return '<tr><td style="width:120px" class="serif">' + esc(r[0]) + '</td><td class="mono">' + esc(r[1]) + "</td></tr>";
  }).join("") + "</tbody></table>";

  h += '<div class="fchips" style="margin-top:12px"><span class="fchip mono" title="源文件（相对仓库根）">' + esc(f.file) + "</span></div>";

  var p = compPreset(f);
  var r = Engine.filmWaterfall({ budget: p.budget, pna: p.pna, dom: p.dom, intl: p.intl, home: p.home, lic: p.lic, rebate: p.rebate }, DB.model.film);
  h += '<h3 class="sec"><span class="no">01</span><span class="t">Comps 瀑布估算</span><span class="en">Waterfall · Comps</span></h3>';
  h += '<div class="kpis">' +
    kpiH("对标预设", esc(p.n), "按类型规则自动选取" + citeN("film", 2), true) +
    kpiH("净利估算", '<span class="' + (r.net >= 0 ? "pos" : "neg") + '">' + usdM(r.net) + "</span>", "总成本 " + usdM(r.totalCost) + " · 收入 " + usdM(r.revenue)) +
    kpiH("回本倍数", (r.multiple || 0).toFixed(2) + "×", DB.model.film.rule2 + "× 经验线" + (r.ruleOfThumb ? "已过" : "未过")) +
    "</div>";
  h += '<div class="chart"><h4>瀑布估算<span class="en">WATERFALL $M</span><span class="cap">预设参数为行业结构均值，非本片真实票房账目</span></h4>' +
    waterfallSvg(Engine.waterfallSteps(r)) + "</div>";
  h += '<p class="note">本节为 comps 估算：以「' + esc(p.n) + '」预设结构类比本片类型与量级；片库快照不含单片预算与票房，勿作为事实数字引用。' + citeN("film", 2) + "</p>";
  h += '<button class="btn" id="toSim">带入模拟器重算 →</button>';

  var kin = (FILMS.list || []).filter(function (x) {
    return x.id !== f.id && (x.g || []).some(function (g) { return (f.g || []).indexOf(g) >= 0; });
  }).slice(0, 6);
  if (kin.length) {
    h += '<h3 class="sec"><span class="no">02</span><span class="t">同类影片</span><span class="en">Same Genre</span></h3><div class="fchips">' +
      kin.map(function (x) { return '<a class="fchip" href="#/films/' + encodeURIComponent(x.id) + '">《' + esc(x.t) + "》 " + esc(x.y || "") + "</a>"; }).join("") +
      "</div>";
  }
  h += '<div class="fchips" style="margin-top:18px"><a class="fchip" href="#/films">← 返回片库</a><a class="fchip" href="#/docs">知识库文档</a><a class="fchip" href="#/glossary">术语库</a></div>';
  return h;
};

BIND.filmPage = function (box) {
  box.addEventListener("click", function (ev) {
    if (ev.target.closest("#toSim")) {
      var f = (FILMS.list || []).filter(function (x) { return x.id === state.param; })[0];
      if (f) { applyPreset(compPreset(f)); location.hash = "#/sim"; }
    }
  });
};

/* ------------------------------------------------------------ 年度日历 */
RENDER.calendar = function () {
  var h = vhead("年度日历", "Industry Calendar",
    [{ b: "口径", t: "2026 既定节点 + 年度惯例" }, { b: "线索", t: "监管 · 工会 · 并购 · 档期 · 披露 · 颁奖" }],
    "产业运行的月度节点：工会合同何时到期续约、监管何时生效、财报季在哪几周锁定口径、中国档期何时开盘、并购走到哪一步。惯例节点按通常月序标注，置信度逐条给。", []);

  h += '<div class="g2">' + DB.calendar.map(function (m) {
    return '<div class="card"><h4>' + esc(m.label) + '<span class="en">' + esc(m.en) + "</span></h4>" +
      m.ev.map(function (e) {
        return '<p><span class="mono">' + esc(e.d) + "</span> <b>" + esc(e.t) + "</b>" + citeN("calendar", e.c) + "<br>" + esc(e.p) + "</p>";
      }).join("") + "</div>";
  }).join("") + "</div>";

  h += '<div class="callout"><span class="ttl">方法论</span>既定节点（合约周年、监管施行日、财季与并购程序）来自台账核验条目；电影节与颁奖季按惯例月序标注，具体日期逐年浮动，不可当日程表使用。' + citeN("calendar", 6) + "</div>";
  h += '<div class="fchips" style="margin-top:18px"><a class="fchip" href="#/studios">并购全程</a><a class="fchip" href="#/china">档期结构</a><a class="fchip" href="#/policy">监管条文</a><a class="fchip" href="#/talent">工会合同</a></div>';
  return h;
};

/* ------------------------------------------------------------ 内容榜 */
RENDER.shows = function () {
  var h = vhead("内容榜", "What Gets Watched",
    [{ b: "口径", t: "Nielsen The Gauge · 公司披露 · Antenna · Ampere" }, { b: "边界", t: "剧集单品榜待核验，见页底" }],
    "观看时长份额里流媒体合计已过近半，YouTube 单一平台压过 Netflix 近一倍——「流媒体 vs 线性」的战争已经结束，下一场是订阅盘子与内容投资的效率战。" + citeN("shows", 1), []);

  h += '<div class="kpis">' + DB.shows.invest.map(function (k, i) {
    return kpiH(esc(k.k), esc(k.v), esc(k.f) + citeN("shows", k.ct), i === 0);
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">观看时长份额</span><span class="en">The Gauge</span></h3>';
  h += '<div class="chart"><h4>电视观看份额<span class="en">SHARE %</span><span class="cap">Nielsen The Gauge，2026-05 期</span></h4>' +
    barChart({ horiz: true, items: DB.shows.gauge.map(function (g) { return { l: g.n, v: g.v, c: "s-navy" }; }), yFmt: function (v) { return v.toFixed(1) + "%"; } }) +
    "</div>" + '<p class="note">口径提示：The Gauge 为美国电视总时长（含时移），流媒体合计含 Netflix/YouTube/Disney+ 等全部大屏应用。' + citeN("shows", 1) + "</p>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">平台盘子</span><span class="en">Platform Scale</span></h3>';
  h += '<table class="bt"><thead><tr><th>平台</th><th class="n">订户 · 触达</th><th>备注</th></tr></thead><tbody>' +
    DB.shows.platforms.map(function (p) {
      return '<tr><td class="serif">' + esc(p.n) + '</td><td class="n mono">' + esc(p.reach) + citeN("shows", p.ct) + "</td><td>" + esc(p.note) + "</td></tr>";
    }).join("") + "</tbody></table>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">内容投资</span><span class="en">Content Spend</span></h3>';
  h += '<div class="callout"><span class="ttl">钱往哪儿去</span>2026 全球内容投资温和增长（+2%）但结构易主：流媒体系合计首破 $1,000 亿成为最大买家；Netflix 开支 ~$180 亿、摊销 $154 亿，差值即递延片库管道。' + citeN("shows", "3 4") + "</div>";

  h += '<h3 class="sec"><span class="no">04</span><span class="t">单品榜缺口</span><span class="en">Honest Gap</span></h3>';
  h += '<div class="fchips"><span class="fchip">Netflix 周榜 · Nielsen 剧集 Top10：口径互斥未核验，暂不制榜</span></div>';
  h += '<p class="note">Netflix 每半年公布的观看小时榜与 Nielsen/Parrot 系单品排名口径互斥（完播定义、时长换算、区域范围），强行合并会造出假榜。核验完成前本节保持空位。' + citeN("shows", 7) + "</p>";

  h += '<div class="fchips" style="margin-top:18px"><a class="fchip" href="#/streaming">流媒体经济学</a><a class="fchip" href="#/studios">平台归属片厂</a><a class="fchip" href="#/tech">生成式 AI 供给</a></div>';
  return h;
};

/* ------------------------------------------------------------ 组合决策器 */
RENDER.slate = function () {
  if (!state.slate) state.slate = Object.assign({}, DB.slate.defaults);
  var h = vhead("组合决策器", "Slate Allocator",
    [{ b: "引擎", t: "五类预设线性求和" }, { b: "参数", t: "与影片模拟器同一模型" }, { b: "输出", t: "组合净利 · 盈利片数" }],
    "绿不绿某部片是单片问题，批多少部各类型是组合问题。调整五类影片的片数，即时看组合总投入、组合净利与结构：这是把「片单融资分散风险」的直觉变成一个可计算的表。", []);

  h += '<div class="deck-box"><div class="dk-head"><h4>组合配置 · 片数可调</h4><span class="live">LIVE RECALC</span><span class="mile note">默认 12 部示例组合</span></div>' +
    '<div class="deck-grid"><div class="deck-ctrl"><h5>各类型片数</h5>';
  DB.slate.cats.forEach(function (c) {
    h += slider("n_" + c.id, c.label, 0, DB.slate.max, 1, state.slate[c.id] || 0, function (v) { return v + " 部"; });
  });
  h += '<h5>操作</h5><button class="btn" id="slateReset">恢复默认配比</button></div><div class="deck-out">' + slateOutHtml() + "</div></div></div>";
  h += '<div class="fchips" style="margin-top:18px"><a class="fchip" href="#/sim">单片模拟器</a><a class="fchip" href="#/content">片单融资研究</a><a class="fchip" href="#/studios">片厂片单逻辑</a></div>';
  return h;
};

function slateCompute() {
  var rows = DB.slate.cats.map(function (c) {
    var p = DB.model.presets.filter(function (x) { return x.id === c.preset; })[0];
    var r = Engine.filmWaterfall({ budget: p.budget, pna: p.pna, dom: p.dom, intl: p.intl, home: p.home, lic: p.lic, rebate: p.rebate }, DB.model.film);
    var n = state.slate[c.id] || 0;
    return { c: c, p: p, r: r, n: n, net: n * r.net, cost: n * r.totalCost };
  });
  var t = { net: 0, cost: 0, films: 0, win: 0 };
  rows.forEach(function (x) {
    t.net += x.net; t.cost += x.cost; t.films += x.n;
    if (x.r.net > 0) t.win += x.n;
  });
  return { rows: rows, t: t };
}

function slateOutHtml() {
  var s = slateCompute(), t = s.t;
  if (!t.films) return empty("片数全为 0：拉动滑杆开始组合。");
  var k = '<div class="kpis">' +
    kpiH("组合总投入", usdM(t.cost), t.films + " 部：制作 + 宣发 + 管理利息") +
    kpiH("组合净利润", '<span class="' + (t.net >= 0 ? "pos" : "neg") + '">' + usdM(t.net) + "</span>", "已扣参与方分成池") +
    kpiH("盈利类别片数", t.win + " / " + t.films, "单片净利为正的类别内片数") +
    kpiH("单片期望", usdM(t.net / t.films), "组合净利 ÷ 总片数") +
    "</div>";
  var steps = s.rows.filter(function (x) { return x.n > 0; }).map(function (x) {
    return { label: x.c.label, v: x.net };
  }).concat([{ label: "组合合计", v: t.net, type: "total" }]);
  var chart = '<div class="chart" style="background:transparent;border-color:var(--deck-line);border-top-color:var(--deck-gold)"><h4 style="color:#fff">组合净利瀑布<span class="cap" style="color:var(--deck-ink-2)">SLATE P&L WATERFALL</span></h4>' +
    waterfallSvg(steps) + "</div>";
  var tbl = '<table class="bt" style="margin-top:12px"><thead><tr><th>类别</th><th class="n">片数</th><th class="n">单片净利</th><th class="n">类别净利</th><th>对标预设</th></tr></thead><tbody>' +
    s.rows.map(function (x) {
      return '<tr><td class="serif">' + esc(x.c.label) + '</td><td class="n">' + x.n + '</td>' +
        '<td class="n mono"><span class="' + (x.r.net >= 0 ? "pos" : "neg") + '">' + usdM(x.r.net) + "</span></td>" +
        '<td class="n mono"><span class="' + (x.net >= 0 ? "pos" : "neg") + '">' + usdM(x.net) + "</span></td>" +
        "<td>" + esc(x.p.n) + "</td></tr>";
    }).join("") + "</tbody></table>";
  var calls =
    '<div class="callout"><span class="ttl">口径：线性求和</span>每类用一部代表片 × 片数直接相加，不含错峰档期、共用宣发摊销与头部片的档期挤兑；组合结论看结构，不看绝对值。' + citeN("slate", 1) + "</div>" +
    '<div class="callout"><span class="ttl">分散的价值</span>类型间净利波动差异是组合的意义：恐怖与中等成本是稳态现金流，头部大片高波动。斯坦福 GSB 研究：组合共同融资降低方差、并不提升单片利润率。' + citeN("slate", 2) + "</div>" +
    '<div class="callout"><span class="ttl">默认配比</span>1 大片 + 4 中等 + 3 恐怖 + 2 动画 + 2 中国主投：12 部混合示意，非任何公司建议。' + citeN("slate", 3) + "</div>";
  return k + chart + tbl + calls;
}

function slateLive() {
  var out = $("#v-slate .deck-out");
  if (out) out.innerHTML = slateOutHtml();
}
window.slateLive = slateLive;

BIND.slate = function (box) {
  $$(".deck-ctrl input[type=range]", box).forEach(function (el) {
    el.addEventListener("input", function () {
      var key = el.id.replace(/^n_/, "");
      state.slate[key] = parseInt(el.value, 10);
      var lab = $("#" + el.id + "V", box);
      if (lab) lab.textContent = el.value + " 部";
      slateLive();
    });
  });
  var rb = $("#slateReset", box);
  if (rb) rb.addEventListener("click", function () {
    state.slate = Object.assign({}, DB.slate.defaults);
    DB.slate.cats.forEach(function (c) {
      var el = $("#n_" + c.id, box);
      if (el) { el.value = state.slate[c.id]; var lab = $("#n_" + c.id + "V", box); if (lab) lab.textContent = state.slate[c.id] + " 部"; }
    });
    slateLive();
  });
};

})();
