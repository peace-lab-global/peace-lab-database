/* ============================================================================
 * Cinelume 影视研究所，市场与公司研究视图
 * 全球票房 / 发行窗口 / 五大片厂 / 流媒体 / 人才经纪 / 内容经济学 / 技术前沿 / 政策 / 风险
 * 每个数字的上标角标对应 cites.js 对应视图段的引用账本条目。
 * ============================================================================ */
(function () {
"use strict";

/* 按 "1 2 3" 空格串或数字批量生成角标 */
function citeN(v, spec) {
  return String(spec == null ? "" : spec).split(" ").filter(Boolean).map(function (n) { return cite(v, parseInt(n, 10)); }).join("");
}

/* ------------------------------------------------------------ 全球票房 */
RENDER.global = function () {
  var g = DB.global;
  var h = vhead("全球票房", "Global Box Office",
    [{ b: "口径", t: "Gower Street / Comscore" }, { b: "单位", t: "十亿美元（$B）" }, { b: "快照", t: DB.meta.asOf }],
    "全球院线在 300-340 亿美元区间徘徊：2025 年 336 亿美元，仍比疫情前低约一成；2026 上半年是 2019 以来最强半年，" +
    "但复苏由票价驱动、人次滞后。区域上本土内容在各票仓全面挤压好莱坞。",
    [{ t: "Gower Street", u: "https://gower.st/" }, { t: "Comscore", u: "https://www.comscore.com/" }]);

  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">全球票房 · 2025</div><div class="v">$33.6<small>B</small></div><div class="f">Gower Street 口径' + cite("global", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">2026 全年预测</div><div class="v">$34.7<small>B</small></div><div class="f">上半年 $16.6B 为 2019 以来最强' + cite("global", 3) + "</div></div>" +
    '<div class="kpi"><div class="k">北美 · 2025</div><div class="v">$8.9<small>B</small></div><div class="f">同比 +1.5%' + cite("global", 2) + "</div></div>" +
    '<div class="kpi"><div class="k">vs 疫情前</div><div class="v">-12<small>%</small></div><div class="f">较 2017-2019 均值' + cite("global", 4) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">年度序列</span><span class="en">Annual Series</span></h3>';
  if (g.series.length) {
    var pts = g.series.map(function (s) { return [s.y + (s.e ? "E" : ""), s.total]; });
    h += '<div class="chart"><h4>全球票房<span class="en">GLOBAL BOX OFFICE $B</span><span class="cap">Gower Street · E 为预测</span></h4>' +
      lineChart({ data: [{ name: "全球", color: "l-navy", pts: pts, area: "area-navy" }], vLabels: true, yFmt: function (v) { return v.toFixed(0); } }) + "</div>";
    h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>年份</th><th class="n">全球 $B</th><th class="n">北美 $B</th><th>注记</th></tr></thead><tbody>' +
      g.series.map(function (s) {
        return "<tr" + (s.e ? ' class="hl"' : "") + '><td>' + esc(s.y) + '</td><td class="n">' + s.total.toFixed(1) + '</td><td class="n">' + (s.na != null ? s.na.toFixed(1) : "—") + "</td><td>" + esc(s.note || "") + "</td></tr>";
      }).join("") + "</tbody></table></div>";
    h += '<div class="callout"><span class="ttl">2026：疫情后最强一年，但成色要拆开看</span>8 月单月 $4.65B 创全球纪录、北美同比 +20%；驱动力是票价与爆款集中，观影人次仍未回到疫前——把"复苏"按人次与票价拆开再下结论。' + cite("global", 3) + cite("global", 11) + "</div>";
  } else h += empty();

  h += '<h3 class="sec"><span class="no">02</span><span class="t">区域结构</span><span class="en">Territories</span></h3>';
  if (g.regions.length) {
    h += '<div class="g3">' + g.regions.map(function (r) {
      return '<div class="card"><h4>' + esc(r.n) + '<span class="en">' + esc(r.en || "") + "</span></h4><div class=\"big\">" + esc(r.v) + "</div><p>" + r.p + (r.ct ? cite("global", r.ct) : "") + "</p></div>";
    }).join("") + "</div>";
    h += '<p class="note">本土内容挤压是共同趋势：中国国产片份额近八成、日本动画创纪录登顶、韩国本土份额约四成——单一全球发行策略在各票仓的边际收益在下降。' + cite("global", 6) + cite("global", 7) + cite("global", 8) + "</p>";
  } else h += empty();

  h += '<h3 class="sec"><span class="no">03</span><span class="t">北美年度 Top 10 · 2025</span><span class="en">Top Films</span></h3>';
  if (g.topFilms.length) {
    h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>#</th><th>影片</th><th>发行</th><th class="n">北美票房</th></tr></thead><tbody>' +
      g.topFilms.map(function (f, i) {
        return '<tr' + (i === 0 ? ' class="hl"' : "") + '><td class="n">' + (i + 1) + '</td><td class="serif">' + esc(f.t) + "</td><td>" + esc(f.s) + '</td><td class="n">' + usdM(f.g) + "</td></tr>";
      }).join("") + "</tbody></table></div>";
    h += '<p class="note">前十均为系列/改编 IP， Disney 凭 $6.58B 全球票房登顶 2025 发行商榜——续集垄断与头部集中是北美市场的同一枚硬币。' + cite("global", 5) + cite("global", 10) + "</p>";
  } else h += empty();
  return h;
};

/* ------------------------------------------------------------ 发行窗口 */
RENDER.windows = function () {
  var w = DB.windows;
  var h = vhead("发行窗口", "Windows & Exhibition",
    [{ b: "主线", t: "窗口回摆：45 天成为新共识" }, { b: "快照", t: DB.meta.asOf }],
    "院线独占窗口从疫情期的 17 天极端回摆到 45 天新共识：Universal 宣布 2027 年起执行 45 天，NATO 呼吁行业最低线，" +
    "Disney 实际均值约 57 天。院线本身仍是薄利高杠杆的周期性行业——AMC 增收仍亏，Cineworld 破产重整后靠债务工具续命。",
    []);

  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">院线独占窗口</div><div class="v">45<small>天</small></div><div class="f">NATO 最低线呼吁，Universal 2027 起执行' + cite("windows", 2) + cite("windows", 3) + "</div></div>" +
    '<div class="kpi"><div class="k">Disney 实际均值</div><div class="v">~57<small>天</small></div><div class="f">2025 年院线窗口' + cite("windows", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">AMC 调整后 EBITDA 率</div><div class="v">~8<small>%</small></div><div class="f">FY2025 营收 $4.85B，净亏 $632M' + cite("windows", 4) + "</div></div>" +
    '<div class="kpi"><div class="k">中国银幕</div><div class="v">9.32<small>万块</small></div><div class="f">全球第一，单银幕产出持续下行' + cite("windows", 6) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">窗口期演变</span><span class="en">Windowing Timeline</span></h3>';
  if (w.timeline.length) {
    h += '<div class="tline">' + w.timeline.map(function (e) {
      return '<div class="ev' + (e.red ? " red" : (e.gold ? " gold" : "")) + '"><div class="d">' + esc(e.d) + '</div><div class="t">' + esc(e.t) + "</div><p>" + e.p + "</p></div>";
    }).join("") + "</div>";
    h += '<p class="note">窗口长度是制片-放映博弈的落点：更短窗口利好流媒体周转，更长窗口保护院线首映价值。PVOD 定价与窗口已政治化。' + cite("windows", 1) + cite("windows", 2) + "</p>";
  } else h += empty();

  h += '<h3 class="sec"><span class="no">02</span><span class="t">院线经济</span><span class="en">Exhibition Economics</span></h3>';
  if (w.exhibition.length) {
    var WC = [4, 5, "6 7"];
    h += '<div class="g2">' + w.exhibition.map(function (x, i) {
      var cs = String(WC[i] || "").split(" ").filter(Boolean).map(function (n) { return cite("windows", parseInt(n)); }).join("");
      return '<div class="card' + (x.red ? " red" : "") + '"><h4>' + esc(x.n) + "</h4><p>" + x.p + cs + "</p></div>";
    }).join("") + "</div>";
  } else h += empty();

  h += '<h3 class="sec"><span class="no">03</span><span class="t">分账与租金</span><span class="en">Rental Split</span></h3>';
  h += '<div class="g2"><div class="card gold"><h4>北美租金率 ~50%</h4><p>院线留下约一半票房，片方租金约占 50%，首周片方份额更高、逐周递减——这是模拟器' + term("租金率") + "的默认参数来源。" + cite("windows", 8) + '</p></div>' +
    '<div class="card"><h4>单银幕产出 · 中国</h4><p class="mono" style="font-size:15px">¥55.6万 / 年</p><p>银幕 93,187 块官方口径，单银幕年产出较 2019 年的 90 万+ 显著下行——银幕扩张透支了单产，院线盈利压力结构性存在。' + cite("windows", 6) + cite("windows", 7) + "</p></div></div>";
  return h;
};

/* ------------------------------------------------------------ 五大片厂 */
RENDER.studios = function () {
  var h = vhead("五大片厂", "Major Studios",
    [{ b: "口径", t: "各公司年报 / IR" }, { b: "单位", t: "十亿美元（$B）" }, { b: "大事", t: "Paramount 收购 WBD 进行中" }],
    "2025-2026 是行业版图重绘的两年：Skydance 完成对 Paramount 的交割，Paramount 再以约 $1,100 亿企业价值收购 WBD——" +
    "好莱坞从'五大'走向'四强 + Netflix 独大'。Disney 以 $6.58B 全球票房与 $94.4B 营收居首。",
    [{ t: "Paramount IR", u: "https://ir.paramount.com/" }, { t: "Disney IR", u: "https://thewaltdisneycompany.com/investor-relations/" }]);

  if (!DB.studios.length) return h + empty();
  var dk = DB.studios[0];
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">Disney 总收入 · FY2025</div><div class="v">$94.4<small>B</small></div><div class="f">娱乐部门 OI $4.7B' + cite("studios", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">WBD 收入 · 2025</div><div class="v">$37.3<small>B</small></div><div class="f">净利润 $727M；被收购进行中' + cite("studios", 3) + "</div></div>" +
    '<div class="kpi"><div class="k">Paramount 收入 · 2025</div><div class="v">~$30<small>B</small></div><div class="f">Skydance 交割后首个完整年' + cite("studios", 5) + "</div></div>" +
    '<div class="kpi"><div class="k">2025 全球票房冠军</div><div class="v">$6.58<small>B</small></div><div class="f">Disney 发行商榜第一' + cite("studios", 12) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">公司卡片</span><span class="en">Company Cards</span></h3>';
  var STC = { Disney: 1, "Comcast · Universal": 2, "Warner Bros. Discovery": 3, "Paramount Skydance": 5, "Sony Pictures": 4 };
  h += '<div class="g2">' + DB.studios.map(function (s) {
    return '<div class="card' + (s.gold ? " gold" : (s.red ? " red" : "")) + '"><h4>' + esc(s.n) + '<span class="en">' + esc(s.en) + "</span></h4>" +
      '<div class="big">' + esc(s.rev) + ' <small>' + esc(s.revNote || "") + "</small></div><p>" + s.p + (STC[s.en] ? cite("studios", STC[s.en]) : "") + "</p>" +
      (s.mna ? '<div class="meta">' + s.mna + "</div>" : "") +
      (s.key ? '<div class="fchips" style="margin-top:10px"><a class="fchip" href="#/studios/' + s.key + '">公司专页 →</a></div>' : "") + "</div>";
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">并购时间线 · 2025-2026</span><span class="en">M&A Timeline</span></h3>';
  var MAC = ["6", "7", "7 8", "7", "9 10", "7", "7"];
  h += '<div class="tline">' + DB.studios[0].timeline.map(function (e, i) {
    var cs = String(MAC[i] || "").split(" ").filter(Boolean).map(function (n) { return cite("studios", parseInt(n)); }).join("");
    return '<div class="ev' + (e.red ? " red" : "") + '"><div class="d">' + esc(e.d) + '</div><div class="t">' + esc(e.t) + "</div><p>" + e.p + cs + "</p></div>";
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">内容开支</span><span class="en">Content Spend</span></h3>';
  h += '<div class="chart"><h4>年度内容开支<span class="en">CONTENT SPEND $B</span><span class="cap">公司披露与 Ampere 口径混排，见引用</span></h4>' +
    barChart({ horiz: true, items: [{ l: "全球内容投资 2026E", v: 255, c: "s-s3" }, { l: "其中流媒体 2026E", v: 100, c: "s-s4" }, { l: "Disney FY26 指引", v: 24, c: "s-navy" }, { l: "Netflix 2026 计划", v: 20, c: "s-gold" }], yFmt: function (v) { return "$" + v + "B"; } }) + "</div>";
  h += '<p class="note">行业内容通胀温和（+2%），但流媒体 2026 年首破 $1,000 亿、超过传统电视成为最大买家——内容预算的定价权已经易主。' + cite("studios", 11) + "</p>";
  return h;
};

/* ------------------------------------------------------------ 流媒体 */
RENDER.streaming = function () {
  var h = vhead("流媒体", "Streaming Economics",
    [{ b: "口径", t: "公司财报 / Nielsen / Antenna" }, { b: "要点", t: "行业已过盈利拐点" }],
    "流媒体已过拐点：Netflix 利润率 29.5% 并指引 31.5%，Disney 流媒体连续盈利，行业月流失率降至 4.6%，" +
    "观看份额 48.6% 创纪录。但'没有自有片厂 + 规模'的玩家（Peacock、Apple TV+）仍在失血——胜负结构已定型。",
    [{ t: "Nielsen Gauge", u: "https://www.nielsen.com/insights/" }, { t: "Antenna", u: "https://www.antenna.live/" }]);

  if (!DB.streaming.length) return h + empty();
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">Netflix 收入 · 2025</div><div class="v">$45.2<small>B</small></div><div class="f">经营利润率 29.5%' + cite("streaming", 1) + "</div></div>" +
    '<div class="kpi"><div class="k">流媒体电视时长份额</div><div class="v">48.6<small>%</small></div><div class="f">2026-05 创纪录，Nielsen Gauge' + cite("streaming", 13) + "</div></div>" +
    '<div class="kpi"><div class="k">行业月流失率</div><div class="v">4.6<small>%</small></div><div class="f">Antenna，2025 年均值改善' + cite("streaming", 12) + "</div></div>" +
    '<div class="kpi"><div class="k">全球内容投资 2026E</div><div class="v">$255<small>B</small></div><div class="f">流媒体首破 $100B' + cite("streaming", 14) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">平台格局</span><span class="en">Platform Table</span></h3>';
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>平台</th><th class="n">订阅 / 规模</th><th class="n">收支状态</th><th>注记</th></tr></thead><tbody>' +
    DB.streaming.map(function (s, i) {
      return "<tr" + (i === 0 ? ' class="hl"' : "") + '><td class="serif">' + esc(s.n) + '</td><td class="n">' + esc(s.subs) + [].concat(s.ct || []).filter(Boolean).map(function (n) { return cite("streaming", n); }).join("") + '</td><td class="n">' + s.st + "</td><td>" + s.p + "</td></tr>";
    }).join("") + "</tbody></table></div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">盈利地图</span><span class="en">Profitability Map</span></h3>';
  h += '<div class="g2">' + DB.streaming.filter(function (s) { return s.profit; }).map(function (s) {
    return '<div class="card"><h4>' + esc(s.n) + "</h4><p>" + s.profit + "</p></div>";
  }).join("") + "</div>" +
    '<p class="note">盈利口径逐家核对自公司财报，季度间有波动。' + cite("streaming", 16) + "</p>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">订阅规模对比</span><span class="en">Subscribers</span></h3>';
  var items = DB.streaming.filter(function (s) { return s.subsM != null; }).map(function (s) { return { l: s.n, v: s.subsM, c: s.subsM > 150 ? "s-navy" : "s-s3" }; });
  h += '<div class="chart"><h4>订阅数（百万）<span class="en">SUBSCRIBERS M</span><span class="cap">各公司最后一次披露口径不一，见引用</span></h4>' +
    barChart({ horiz: true, items: items, yFmt: function (v) { return v + "M"; } }) + "</div>";
  h += '<p class="note">Netflix 2025 年起停披季度订户数（最后披露 3.016 亿，2026-01 称超 3.25 亿）；各平台披露口径与时点不一，本图仅作量级对比。' + cite("streaming", 3) + cite("streaming", 4) + "</p>";

  h += '<div class="callout"><span class="ttl">CEO 要点</span>流媒体的胜负结构已定型：自有片厂 + 全球规模 + 广告漏斗三者齐备才有资格盈利。' +
    "Netflix 用'不追价收购 WBD'换来战略定力——纪律性资本配置本身已成为竞争力。" + cite("streaming", 5) + "</div>";
  return h;
};

/* ------------------------------------------------------------ 人才与经纪 */
RENDER.talent = function () {
  var t = DB.talent;
  var h = vhead("人才与经纪", "Talent & Agencies",
    [{ b: "体系", t: "WGA / SAG-AFTRA / DGA / IATSE" }, { b: "窗口", t: "下一轮谈判潮 2027" }],
    "劳资结构是好莱坞的成本宪法：WGA 与 SAG-AFTRA 已在 2026 年续约至 2030，DGA 与 IATSE 2027 年中到期——" +
    "2026-2027 上半年是项目排期与成本锁定的相对安全期。经纪业资本已易主：CAA 归家族资本，Endeavor 归 PE。",
    []);

  if (!t.unions.length) return h + empty();
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">WGA 合约至</div><div class="v">2030</div><div class="f">2026 新约已批准' + cite("talent", 2) + "</div></div>" +
    '<div class="kpi"><div class="k">SAG-AFTRA 合约至</div><div class="v">~2030</div><div class="f">2026-06 批准四年期' + cite("talent", 4) + "</div></div>" +
    '<div class="kpi"><div class="k">DGA / IATSE 到期</div><div class="v" style="font-size:20px">2027 年中</div><div class="f">下一轮谈判窗口' + cite("talent", 6) + cite("talent", 7) + "</div></div>" +
    '<div class="kpi"><div class="k">A-list 前保区间</div><div class="v" style="font-size:20px">$10-30M</div><div class="f">另有 gross 后端个案' + cite("talent", 8) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">工会协议现状</span><span class="en">Union Agreements</span></h3>';
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>协议</th><th>期限</th><th>核心条款</th></tr></thead><tbody>' +
    t.unions.map(function (u, i) {
      return '<td class="serif">' + esc(u.n) + "</td><td>" + esc(u.term) + cite("talent", i + 1) + "</td><td>" + u.d + "</td>";
    }).map(function (r) { return "<tr>" + r + "</tr>"; }).join("") + "</tbody></table></div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">片酬结构</span><span class="en">Compensation</span></h3>';
  var PC = [8, 9, 2];
  h += '<div class="g2">' + t.pay.map(function (p, i) {
    return '<div class="card' + (p.gold ? " gold" : "") + '"><h4>' + esc(p.n) + "</h4><p>" + p.d + (PC[i] ? cite("talent", PC[i]) : "") + "</p></div>";
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">经纪格局</span><span class="en">Agencies</span></h3>';
  var AC = [10, 11, null, "12 13"];
  h += '<div class="g3">' + t.agencies.map(function (a, i) {
    return '<div class="card"><h4>' + esc(a.n) + "</h4><p>" + a.d + citeN("talent", AC[i]) + "</p></div>";
  }).join("") + "</div>";
  h += '<div class="callout"><span class="ttl">劳资稳定窗口</span>2026-2027 上半年没有头部工会谈判：排期、成本与 AI 条款均处于协议稳定期。' +
    "但 WGA 的 AI 许可通知义务与 SAG 的数字复制品同意条款已写入合约——所有涉及 AI 的用工合同必须过一遍条款合规。" + cite("talent", 2) + cite("talent", 3) + "</div>";
  return h;
};

/* ------------------------------------------------------------ 内容经济学 */
RENDER.content = function () {
  var c = DB.content;
  var h = vhead("内容经济学", "Content Economics",
    [{ b: "覆盖", t: "预算档位 / 激励 / 完片担保 / 合拍 / IP" }, { b: "激励", t: "各国费率逐国核实" }],
    "一部电影的利润结构在绿光之前就已定型：预算档位决定回本难度，税务激励决定净成本，完片担保与预售决定融资结构，" +
    "IP 属性决定票房天花板。2024 全球 Top 10 全部为续集/系列——原创的存活空间集中在小成本类型片。",
    [{ t: "BFI AVEC", u: "https://www.bfi.org.uk/" }, { t: "CNC", u: "https://www.cnc.fr/" }]);

  if (!c.tiers.length) return h + empty();
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">A级大片预算</div><div class="v" style="font-size:20px">$150-400M</div><div class="f">动画 $150-250M' + cite("content", 1) + cite("content", 2) + "</div></div>" +
    '<div class="kpi"><div class="k">恐怖类型片回报</div><div class="v">5-10×</div><div class="f">Terrifier 3：$2M 预算' + cite("content", 3) + "</div></div>" +
    '<div class="kpi"><div class="k">英国 AVEC</div><div class="v">34<small>%</small></div><div class="f">VFX 加成至 39%' + cite("content", 5) + "</div></div>" +
    '<div class="kpi"><div class="k">完片担保费率</div><div class="v">2-3<small>%</small></div><div class="f">两大服务商 2026-07 合并' + cite("content", 14) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">预算档位</span><span class="en">Budget Tiers</span></h3>';
  var TC = ["1 4", 2, 1, 3];
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>档位</th><th class="n">制作预算</th><th>经济学</th></tr></thead><tbody>' +
    c.tiers.map(function (x, i) { return '<tr><td class="serif">' + esc(x.n) + '</td><td class="n">' + esc(x.b) + citeN("content", TC[i]) + "</td><td>" + x.d + "</td></tr>"; }).join("") + "</tbody></table></div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">税务激励地图</span><span class="en">Incentive Map</span></h3>';
  var IC = [5, 6, 7, 8, 9, 10, 11, 12, 13];
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>地区</th><th class="n">费率</th><th>要点</th></tr></thead><tbody>' +
    c.incentives.map(function (x, i) {
      return "<tr" + (i === 0 ? ' class="hl"' : "") + '><td class="serif">' + esc(x.c) + '</td><td class="n">' + esc(x.r) + (IC[i] ? cite("content", IC[i]) : "") + "</td><td>" + x.d + "</td></tr>";
    }).join("") + "</tbody></table></div>";
  h += '<div class="callout"><span class="ttl">VFX 成为激励竞赛焦点</span>英国净额 29.25%、爱尔兰 40%、法国最高 40%——后期与虚拟制片选址可在激励间套利，' +
    "签约前必须锁定各国对'VFX 支出'的定义细则。" + cite("content", 5) + cite("content", 6) + cite("content", 9) + "</div>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">完片担保与片单融资</span><span class="en">Bonds & Slate Finance</span></h3>';
  h += '<div class="g2">' + c.bonds.map(function (x, i) { return '<div class="card"><h4>' + esc(x.n) + "</h4><p>" + x.d + (i === 0 ? cite("content", 14) : cite("content", 15)) + "</p></div>"; }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">04</span><span class="t">合拍协议</span><span class="en">Co-productions</span></h3>';
  h += '<div class="g2">' + c.coprod.map(function (x, i) { return '<div class="card gold"><h4>' + esc(x.n) + "</h4><p>" + x.d + citeN("content", i === 1 ? "16 19" : 16) + "</p></div>"; }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">05</span><span class="t">IP 经济</span><span class="en">IP Economics</span></h3>';
  h += '<div class="callout red"><span class="ttl">片单组合的含义</span>2024 全球 Top 10 全部为续集/系列，原创无一进 Top 15；2025 由《哪吒 2》登顶——' +
    "可行组合是'少数大 IP 系列 + 一篮子小成本类型片'，中间成本原创最危险。PG-13 是北美票房占比最高的分级。" + cite("content", 17) + cite("content", 18) + "</div>";
  return h;
};

/* ------------------------------------------------------------ 技术前沿 */
RENDER.tech = function () {
  var t = DB.tech;
  var h = vhead("技术前沿", "Technology & AI",
    [{ b: "主线", t: "从用 AI 工具到持有 AI 产能" }, { b: "合规", t: "双轨：判例 + 立法" }],
    "生成式 AI 在影视已完成三次落地：Netflix 首个 GenAI 成片镜头、Lionsgate 入股 Runway 并授权片库训练、" +
    "Sora 2 上线引发版权政策反转。监管双轨并行——美国判例确立'训练或可 fair use、盗版数据源必赔'，欧盟 2026-08 起强制标注。",
    []);

  if (!t.tools.length) return h + empty();
  h += '<div class="kpis">' +
    '<div class="kpi dark"><div class="k">Netflix GenAI 首例</div><div class="v" style="font-size:19px">成片镜头</div><div class="f">2025-07《El Eternauta》' + cite("tech", 4) + "</div></div>" +
    '<div class="kpi"><div class="k">AI 训练侵权和解</div><div class="v">$1.5<small>B</small></div><div class="f">Bartz v. Anthropic' + cite("tech", 7) + "</div></div>" +
    '<div class="kpi"><div class="k">EU AI 强制标注</div><div class="v" style="font-size:19px">2026-08-02</div><div class="f">AI Act 第 50 条生效' + cite("tech", 13) + "</div></div>" +
    '<div class="kpi"><div class="k">Sora 2 上线</div><div class="v" style="font-size:19px">2025-09</div><div class="f">opt-out 引爆后改 opt-in' + cite("tech", 1) + "</div></div>" +
    "</div>";

  h += '<h3 class="sec"><span class="no">01</span><span class="t">工具与片厂绑定</span><span class="en">Tools & Studio Deals</span></h3>';
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>主体</th><th>状态</th><th>要点</th></tr></thead><tbody>' +
    t.tools.map(function (x, i) { var TC2 = [1, 2, 3, 4]; return "<tr" + (i === 0 ? ' class="hl"' : "") + '><td class="serif">' + esc(x.n) + '</td><td>' + esc(x.s) + "</td><td>" + x.d + cite("tech", TC2[i]) + "</td></tr>"; }).join("") + "</tbody></table></div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">诉讼与规则时间线</span><span class="en">Litigation & Rules</span></h3>';
  h += '<div class="tline">' + t.lawsuits.map(function (x, i) {
    var LC = [5, 7, 6, 13];
    return '<div class="ev' + (x.red ? " red" : "") + '"><div class="d">' + esc(x.d) + '</div><div class="t">' + esc(x.n) + "</div><p>" + x.d2 + (LC[i] ? cite("tech", LC[i]) : "") + "</p></div>";
  }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">03</span><span class="t">数字复制品立法</span><span class="en">Digital Replicas</span></h3>';
  h += '<div class="g2">' + t.laws.map(function (x, i) { var WC = [8, 9, 10]; return '<div class="card"><h4>' + esc(x.n) + "</h4><p>" + x.d + cite("tech", WC[i]) + "</p></div>"; }).join("") + "</div>";

  h += '<h3 class="sec"><span class="no">04</span><span class="t">虚拟制片与摄影机</span><span class="en">Virtual Production</span></h3>';
  h += '<div class="g2"><div class="card gold"><h4>LED volume / StageCraft</h4><p>ILM StageCraft 官方口径全球 5 个摄影棚；代表项目《曼达洛人》验证管线，' +
    "但独立的成本节约审计数据缺位——评估投入产出应以自身片单试点为准。" + cite("tech", 11) + "</p></div>" +
    '<div class="card"><h4>摄影机格局</h4><p>RED 已被尼康收购（2024-04 完成交割）；高端院线制作以 ARRI ALEXA 35 与 Sony VENICE 2 / BURANO 为主力，官方市占统计缺位。' + cite("tech", 12) + "</p></div></div>";
  h += '<div class="callout"><span class="ttl">CEO 要点</span>AI 合同要设诉讼结果 contingent 条款：司法部在 NYT 案站边 OpenAI、而片厂诉 Midjourney 仍在推进——' +
    "生成式训练与输出的侵权风险尚无定论，训练授权与素材来源合规链现在是签约必备条款。" + cite("tech", 5) + cite("tech", 6) + "</div>";
  return h;
};

/* ------------------------------------------------------------ 政策与监管 */
RENDER.policy = function () {
  var p = DB.policy;
  var h = vhead("政策与监管", "Policy & Regulation",
    [{ b: "覆盖", t: "分级 / 审查 / 激励 / AI / 窗口" }],
    "监管决定市场的准入与边界：中国以备案审查与配额管理市场，美国以分级与反垄断自律为主，欧盟以 AI 标注与平台规则见长，" +
    "法国则以窗口期法令保护院线。对跨国运营者，合规链是成本，更是可入性本身。",
    []);

  if (!p.items.length) return h + empty();
  h += '<h3 class="sec"><span class="no">01</span><span class="t">监管要点</span><span class="en">Regulatory Items</span></h3>';
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>地区</th><th>事项</th><th>要点</th></tr></thead><tbody>' +
    p.items.map(function (x, i) { return '<td class="serif">' + esc(x.r) + '</td><td class="serif">' + esc(x.n) + "</td><td>" + x.d + cite("policy", i + 1) + "</td>"; }).map(function (r) { return "<tr>" + r + "</tr>"; }).join("") + "</tbody></table></div>";

  h += '<h3 class="sec"><span class="no">02</span><span class="t">关键时间线</span><span class="en">Timeline</span></h3>';
  var PTC = [6, 2, 5, 7, 4];
  h += '<div class="tline">' + (p.timeline || []).map(function (e, i) {
    return '<div class="ev' + (e.red ? " red" : "") + '"><div class="d">' + esc(e.d) + '</div><div class="t">' + esc(e.t) + "</div><p>" + e.p + (PTC[i] ? cite("policy", PTC[i]) : "") + "</p></div>";
  }).join("") + "</div>";
  return h;
};

/* ------------------------------------------------------------ 风险与红线 */
RENDER.redlines = function () {
  var h = vhead("风险与红线", "Risk Register",
    [{ b: "用法", t: "触线即停" }, { b: "性质", t: "跨视图综合判断" }],
    "把前面所有视图放在一起读，风险不是清单而是结构：头部依赖、政治性敞口、平台胜负已定、AI 合规未定、劳资 2027 再启。" +
    "每条红线给出触发条件与对应动作，触线即停。",
    []);

  if (!DB.redlines.length) return h + empty();
  h += '<div class="tbl-wrap"><table class="bt"><thead><tr><th>#</th><th>风险</th><th class="c">级别</th><th>结构</th><th>对应动作</th></tr></thead><tbody>' +
    DB.redlines.map(function (r, i) {
      var tag = r.l === "红" ? "red" : (r.l === "金" ? "gold" : "");
      return "<tr><td class=\"n\">" + (i + 1) + '</td><td class="serif">' + esc(r.n) + '</td><td class="c"><span class="tag ' + tag + '">' + esc(r.l) + '</span></td><td>' + r.d + "</td><td>" + r.a + "</td></tr>";
    }).join("") + "</tbody></table></div>";
  h += '<p class="note">级别语义：红 = 结构性、不可对冲，触线即停；金 = 需主动管理，设对冲；灰 = 监测项。' + DB.redlines.map(function (_, i) { return cite("redlines", i + 1); }).join("") + "</p>";
  return h;
};
})();
