/* ============================================================================
 * Cinelume 影视研究所，重算引擎
 * 确定性：同输入必同输出。参数读 DB.model，与数据层同源。
 * 两个模型：影片分账瀑布（sim 视图）与市场评分（score 视图）。
 * ============================================================================ */

var Engine = (function () {
"use strict";

/* ------------------------------------------------------------ 影片分账瀑布 */
/* inp（百万美元）: budget 制作预算, pna 宣发, dom 北美票房, intl 海外票房,
   home 家庭娱乐与数字, lic 流媒体与电视授权, rebate 税务激励返还率 0-1
   A: rentalDom 北美租金率, rentalIntl 海外租金率, overhead 管理与利息比率,
      pool 参与方池比例, rule2 票房回本经验倍数 */
function filmWaterfall(inp, A) {
  var rentalsDom = inp.dom * A.rentalDom;
  var rentalsIntl = inp.intl * A.rentalIntl;
  var rebates = inp.budget * inp.rebate;
  var revenue = rentalsDom + rentalsIntl + inp.home + inp.lic;
  var overheadCost = (inp.budget + inp.pna) * A.overhead;
  var totalCost = inp.budget + inp.pna + overheadCost;
  var netPre = revenue - totalCost + rebates;
  var cashBE = totalCost - rebates;                    /* 现金盈亏平衡收入 */
  var participants = netPre > 0 ? Math.max(0, revenue - cashBE) * A.pool : 0;
  var net = netPre - participants;
  var multiple = revenue / totalCost;                  /* 总收入 / 总成本 */
  var ruleOfThumb = revenue >= totalCost * A.rule2;    /* 经验法则回本 */
  var margin = totalCost > 0 ? net / totalCost : 0;
  /* 盈亏平衡所需北美票房：其余项不变解 revenue = cashBE */
  var needDom = Math.max(0, (cashBE - rentalsIntl - inp.home - inp.lic) / A.rentalDom);
  return {
    inp: inp, A: A,
    rentalsDom: rentalsDom, rentalsIntl: rentalsIntl, rebates: rebates,
    revenue: revenue, totalCost: totalCost, overheadCost: overheadCost,
    netPre: netPre, cashBE: cashBE, participants: participants,
    net: net, multiple: multiple, margin: margin,
    ruleOfThumb: ruleOfThumb, breakEven: net >= 0, needDom: needDom
  };
}

/* 瀑布步骤表（用于渲染与 SVG 瀑布图） */
function waterfallSteps(r) {
  var t = 0, steps = [];
  steps.push({ k: "rev-dom", label: "北美票房租金", v: r.rentalsDom, type: "up" });
  steps.push({ k: "rev-intl", label: "海外票房租金", v: r.rentalsIntl, type: "up" });
  steps.push({ k: "rev-home", label: "家庭娱乐与数字", v: r.inp.home, type: "up" });
  steps.push({ k: "rev-lic", label: "流媒体与电视授权", v: r.inp.lic, type: "up" });
  steps.push({ k: "rebate", label: "税务激励返还", v: r.rebates, type: "up" });
  steps.push({ k: "budget", label: "制作预算", v: -r.inp.budget, type: "down" });
  steps.push({ k: "pna", label: "宣发 P&A", v: -r.inp.pna, type: "down" });
  steps.push({ k: "oh", label: "管理与利息", v: -r.overheadCost, type: "down" });
  steps.push({ k: "parts", label: "参与方分成", v: -r.participants, type: "down" });
  steps.push({ k: "net", label: "净利润", v: r.net, type: "total" });
  return steps;
}

/* ------------------------------------------------------------ 市场评分 */
/* t: {dims:{demand,growth,incentive,entry,protect}} 各 1-5；weights 各 0-1 */
function scoreTerritory(dims, weights) {
  var total = 0, wsum = 0, parts = {};
  Object.keys(weights).forEach(function (k) {
    var v = dims[k] == null ? 3 : dims[k];
    parts[k] = { v: v, w: weights[k], c: v * weights[k] };
    total += v * weights[k];
    wsum += weights[k];
  });
  var s = wsum > 0 ? total / wsum : 0;
  var th = DB.model.scoreThresholds;
  var tier = s >= th[0] ? 1 : (s >= th[1] ? 2 : 3);
  return { total: s, tier: tier, parts: parts };
}

/* ------------------------------------------------------------ 图表辅助 */
function niceMax(v) {
  if (v <= 0) return 1;
  var mag = Math.pow(10, Math.floor(Math.log10(v)));
  var n = v / mag;
  var f = n <= 1 ? 1 : (n <= 2 ? 2 : (n <= 2.5 ? 2.5 : (n <= 5 ? 5 : 10)));
  return f * mag;
}
function fmtM(v) { /* 百万美元 → 紧凑显示 */
  if (Math.abs(v) >= 1000) return (v / 1000).toFixed(v % 1000 === 0 ? 0 : 1) + "B";
  return Math.round(v * 10) / 10 + "";
}

return {
  filmWaterfall: filmWaterfall,
  waterfallSteps: waterfallSteps,
  scoreTerritory: scoreTerritory,
  niceMax: niceMax,
  fmtM: fmtM
};
})();
