/* ============================================================================
 * Cinelume 影视研究所，中国市场专题视图
 * 数据源：国家电影局年度通报、灯塔系榜单、上市公司年报，逐条见 cites.js china 段
 * ============================================================================ */
(function () {
"use strict";

RENDER.china = function () {
  var c = DB.china;
  var last = c.series[c.series.length - 1] || {};
  var lastFull = c.series.filter(function (s) { return !s.ytd; }).pop() || last;
  var h = vhead("中国市场", "China Film Market",
    [{ b: "口径", t: "国家电影局年度通报" }, { b: "范围", t: "内地市场（不含服务费口径差异见引用）" }, { b: "更新", t: DB.meta.asOf }],
    "全球第二大票仓与全球第一大银幕市场：九万块银幕、档期高度集中、国产份额近八成。2025 年《哪吒 2》把单市场纪录打到影史前五，" +
    "2026 年高基数回落——把年度数据、档期结构、配额机制与出品方财报放在一起读，才不至于线性外推。",
    [{ t: "国家电影局", u: "https://www.chinafilm.gov.cn/" }, { t: "灯塔专业版", u: "https://www.lighthouse11.com/" }]);

  /* KPI */
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">年度票房 · ' + esc(last.y) + (last.ytd ? " YTD" : "") + '</div><div class="v">¥' + last.total + "<small>亿</small></div>" +
    '<div class="f">' + (last.note ? esc(last.note) : "国家电影局口径") + cite("china", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">观影人次 · ' + esc(lastFull.y) + " 全年</div><div class=\"v\">" + (lastFull.attendance || "—") + "<small>亿</small></div>" +
    "<div class=\"f\">国产份额 " + pctf(lastFull.ds, 2) + cite("china", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">银幕数</div><div class="v">' + (c.screensW || "—") + "<small>万块</small></div>" +
    '<div class="f">全球第一，增长近乎停滞' + cite("china", 5) + "</div></div>" +
    '<div class="kpi"><div class="k">全球份额</div><div class="v">' + (c.globalShare || "—") + "<small>%</small></div>" +
    '<div class="f">2025 年度全球冠军为中国影片' + cite("china", 18) + "</div></div>" +
    "</div>";

  /* 01 年度序列 */
  h += '<h3 class="sec"><span class="no">01</span><span class="t">年度序列</span><span class="en">Annual Series</span></h3>';
  if (c.series.length) {
    var pts = c.series.filter(function (s) { return !s.ytd; }).map(function (s) { return [String(s.y), s.total]; });
    h += '<div class="chart"><h4>全国电影总票房<span class="en">BOX OFFICE ¥100M</span><span class="cap">亿元 · 国家电影局口径</span></h4>' +
      lineChart({ data: [{ name: "总票房", color: "l-navy", pts: pts, area: "area-navy" }], vLabels: true, yFmt: function (v) { return Math.round(v); } }) + "</div>";
    h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>年份</th><th class="n">总票房（亿元）</th><th class="n">观影人次（亿）</th><th class="n">银幕（万块）</th><th class="n">国产份额</th><th>注记</th></tr></thead><tbody>' +
      c.series.map(function (s, i) {
        var SC = [3, 2, 1, 4];
        return "<tr" + (s.ytd ? ' class="hl"' : "") + "><td>" + s.y + (s.ytd ? " YTD" : "") + '</td><td class="n">' + s.total + '</td><td class="n">' + (s.attendance || "—") + '</td><td class="n">' + (s.screensW || "—") + '</td><td class="n">' + (s.ds != null ? pctf(s.ds, 2) : "—") + "</td><td>" + esc(s.note || "") + (SC[i] ? cite("china", SC[i]) : "") + "</td></tr>";
      }).join("") + "</tbody></table></div>";
    h += '<p class="note">银幕 9.32 万块增长近乎停滞，单银幕年产出约 ¥55.6 万（推算），较 2019 年 90 万+ 显著下行。' + cite("china", 6) + "</p>";
    h += '<div class="callout"><span class="ttl">2026：高基数回落，勿线性外推</span>2025 年被《哪吒 2》抬到 518 亿的非常态高位；2026 上半年 173 亿（同比约 -41%）、春节档 57.52 亿（约 -40%），市场回归常态中枢。估值与片单决策应设双情景。' + cite("china", 4) + cite("china", 9) + "</div>";
  } else h += empty();

  /* 02 档期结构 */
  h += '<h3 class="sec"><span class="no">02</span><span class="t">档期结构 · 2025</span><span class="en">Release Seasons</span></h3>';
  if (c.seasons.length) {
    h += '<div class="chart"><h4>主要档期票房<span class="en">SEASONS</span><span class="cap">亿元 · 2025</span></h4>' +
      barChart({ items: c.seasons.map(function (s) { return { l: s.n, v: s.box, c: s.n === "春节档" ? "s-gold" : "s-navy" }; }), yFmt: function (v) { return Math.round(v); } }) + "</div>";
    h += '<p class="note">四大档期合计约 283 亿，占全年约 55%；《哪吒 2》单片占全年约 29.8%——头部依赖极端化是市场结构的核心风险。' + cite("china", 10) + "</p>";
  } else h += empty();

  /* 03 年度片单 */
  h += '<h3 class="sec"><span class="no">03</span><span class="t">年度片单 · 2025 Top 10</span><span class="en">Top Films</span></h3>';
  if (c.topFilms.length) {
    h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>#</th><th>影片</th><th class="n">内地票房（亿元）</th></tr></thead><tbody>' +
      c.topFilms.map(function (f, i) {
        return '<tr' + (i === 0 ? ' class="hl"' : "") + '><td class="n">' + (i + 1) + '</td><td class="serif">' + esc(f.t) + '</td><td class="n">' + f.box + "</td></tr>";
      }).join("") + "</tbody></table></div>";
    h += '<p class="note">《哪吒之魔童闹海》全球超 159 亿元（约 22 亿美元），登全球影史前五、创单一市场纪录——但海外仅约 1.4 亿美元，出海收益仍不足一成。' + cite("china", 7) + cite("china", 8) + "</p>";
  } else h += empty();

  /* 04 进口与配额 */
  h += '<h3 class="sec"><span class="no">04</span><span class="t">进口片与配额机制</span><span class="en">Imports & Quota</span></h3>';
  if (c.quota.length) {
    h += '<div class="g2">';
    var QC = [12, 13, null, 11, null];
    h += '<div class="card"><h4>配额与发行双寡头</h4><ul>' + c.quota.map(function (q, i) { return "<li>" + q + (QC[i] ? cite("china", QC[i]) : "") + "</li>"; }).join("") + "</ul></div>";
    h += '<div class="card gold"><h4>进口片份额三年走势</h4><p class="mono" style="font-size:15px">' + esc(c.importTrend || "") + "</p><p>进口份额自 2012 年峰值后长期走低，2025 年约两成；全年进口冠军《疯狂动物城 2》内地破 33 亿，登影史进口片榜首。" + cite("china", 11) + "</p></div>";
    h += "</div>";
  } else h += empty();

  /* 05 出品方格局 */
  h += '<h3 class="sec"><span class="no">05</span><span class="t">出品方格局 · 2025 财报</span><span class="en">Studios & Players</span></h3>';
  if (c.producers.length) {
    h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>公司</th><th>2025 年成绩</th><th>口径</th></tr></thead><tbody>' +
      c.producers.map(function (p) {
        return '<tr><td class="serif">' + esc(p.n) + '</td><td>' + p.r + "</td><td>" + esc(p.s || "") + "</td></tr>";
      }).join("") + "</tbody></table></div>";
    h += '<p class="note">利润集中度肉眼可见：光线（+472%）与猫眼（+119%）靠 IP 与票务平台赚钱，中影微利、博纳连亏——内容 IP 与平台是利润池，发行与院线重资产承压。' + cite("china", 14) + "</p>";
  } else h += empty();

  /* 06 政策 */
  h += '<h3 class="sec"><span class="no">06</span><span class="t">政策与监管</span><span class="en">Policy</span></h3>';
  if (c.policy.length) {
    var PC = [16, 17, 15, 19];
    h += '<div class="tline">' + c.policy.map(function (p, i) {
      return '<div class="ev' + (p.red ? " red" : "") + '"><div class="d">' + esc(p.d) + '</div><div class="t">' + esc(p.t) + "</div><p>" + p.p + (PC[i] ? cite("china", PC[i]) : "") + "</p></div>";
    }).join("") + "</div>";
  } else h += empty();

  h += '<div class="callout red"><span class="ttl">CEO 要点</span>微短剧 2024 年市场规模 504 亿元已超全年电影票房，且 2026 年监管划下 11 条红线——长电影公司正面对内容形态的正面竞争与转型窗口；出海（哪吒 2 海外 <7%）需要独立策略而非自然外溢。' + cite("china", 15) + cite("china", 8) + "</div>";
  return h;
};
})();
