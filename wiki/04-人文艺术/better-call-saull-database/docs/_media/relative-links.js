/*!
 * 修复正文里的链接：相对路径 与 同页锚点
 *
 * 一、相对路径
 * docsify 的 relativePath 默认为 false：正文里任何不以 / 开头的链接目标都被当作"仓库根相对"
 * 处理（toURL 直接拼成 #/ + 目标）。而本仓库的 Markdown 要同时在 GitHub 和编辑器里可读，
 * 写法是常规相对路径。于是 997 篇文档里约 1300 个 ./ 与 ../ 链接在网页端指向错误路径
 * （#/./00-宪法/、#/../prostitution/），点击即 404。
 *
 * 不能改成 relativePath: true：那会让自动生成的 _sidebar.md 里根相对的链接也被冠上当前页面
 * 目录，整棵导航树失效。因此只能在渲染后的 DOM 上按当前路由还原真实路径。
 *
 * 只处理 ./ 与 ../ 开头两种确定形态；裸写法（03-犯罪形态/）与根相对链接、docsify 自己的
 * 标题锚点（#/drugs/README?id=…）同形，无法在浏览器里区分，所以由 scripts/check-links.py
 * 在 CI 拦下——它会按 docsify 的规则解析每个链接，要求相对意图必须写全 ./。
 *
 * 二、同页锚点
 * 标题的 DOM id 由 docsify 的 slugify 生成，保留中文标点（"二、核心法规与规范性文件"）；
 * 而作者手写的 #锚点 按 GitHub 习惯把标点去掉了（"#二核心法规与规范性文件"）。docsify 把这个
 * 去掉标点的写法原样搬进 ?id=，渲染后 he() 用 document.querySelector("#" + id) 找不到元素，
 * 于是正文目录里这类链接全部点不动——实测 information-security/06-电子证据与取证 有 6/30 失效。
 * GitHub 上同一批链接是好的，所以不能反过来改内容去迁就 docsify。
 *
 * 做法：先按 ?id= 查 DOM，查不到的才可能是坏锚点（本来能滚到的链接绝不会被改动），再拿本页面
 * 真实标题 id 的规范化形式去匹配——标点与空格一律剔除后同名则直接采用，否则要求前缀匹配唯一
 * （#一人员角色类 → "一、人员角色类（800+条）"）。匹配不唯一或匹配不上就原样留着，
 * 最坏结果是维持现状，不会把好链接改坏。
 *
 * 跨页锚点（[x](other.md#y)）在渲染期无从下手：目标 DOM 还不存在。但 docsify 的 toURL 会先把
 * 目标里的第一个 # 换成 ?id=（P 函数），落地后的路由就是 #/other.md?id=y，于是可以在新页面
 * 渲染完成时按同一套规则改写 location 里的 id 并补一次定位（repairCurrentAnchor）。
 * 这样作者只管按 GitHub 习惯写锚点，两个渲染端都能跳。
 *
 * 由 docs/index.html 通过 plugins 注册。
 */
(function () {
  'use strict';

  var RELATIVE_RE = /^\.{1,2}\//;

  function safeDecode(s) {
    try {
      return decodeURIComponent(s);
    } catch (e) {
      return null; // 孤立的 %，交回 docsify 处理
    }
  }

  // 与 scripts/build-site-index.py 的 encode_link 保持一致：% 必须先替换
  function encodeLink(path) {
    return path.replace(/%/g, '%25').replace(/ /g, '%20').replace(/#/g, '%23').replace(/\?/g, '%3F');
  }

  function normalize(path, keepTrail) {
    var out = [];
    var segs = path.split('/');
    for (var i = 0; i < segs.length; i++) {
      var s = segs[i];
      if (s === '' || s === '.') continue;
      if (s === '..') {
        if (out.length) out.pop(); // 越出仓库根没有意义，直接吞掉
        continue;
      }
      out.push(s);
    }
    var joined = out.join('/');
    if (keepTrail && joined) joined += '/';
    return joined;
  }

  // 当前路由，如 #/laws/uk/README?x=1 -> "laws/uk/README"；无法解析时 null
  function routePath() {
    var hash = String(location.hash || '');
    if (hash.indexOf('#/') !== 0) return null;
    return safeDecode(hash.slice(2).split(/[?#]/)[0]);
  }

  // 当前文档所在目录，如 #/laws/uk/README?x=1 -> "laws/uk/"
  function currentDir() {
    var path = routePath();
    if (!path) return '';
    var k = path.lastIndexOf('/');
    return k < 0 ? '' : path.slice(0, k + 1);
  }

  function repairHref(href, dir) {
    if (href.slice(0, 2) !== '#/') return null;
    var body = href.slice(2);
    var suffix = '';
    var cut = body.search(/[?#]/);
    if (cut >= 0) {
      suffix = body.slice(cut);
      body = body.slice(0, cut);
    }
    if (!RELATIVE_RE.test(body)) return null;
    var raw = safeDecode(body);
    if (raw === null) return null;

    var target = normalize(dir + raw, /\/$/.test(raw));
    if (!target) return null;
    return '#/' + encodeLink(target) + suffix;
  }

  // 标题匹配用的规范化键：大小写、标点、空格、emoji 一律剔除，只留字母与数字
  function slugKey(s) {
    return String(s).toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
  }

  function headingIndex(main) {
    var keys = [];
    var ids = [];
    var hs = main.querySelectorAll('h1[id],h2[id],h3[id],h4[id],h5[id],h6[id]');
    for (var i = 0; i < hs.length; i++) {
      var id = hs[i].getAttribute('id');
      if (!id) continue;
      keys.push(slugKey(id));
      ids.push(id);
    }
    return { keys: keys, ids: ids };
  }

  function resolveHeading(index, wanted) {
    var key = slugKey(wanted);
    if (!key) return null;
    var hit = null;
    var hits = 0;
    for (var i = 0; i < index.keys.length; i++) {
      if (index.keys[i] === key) return index.ids[i];
      if (index.keys[i].slice(0, key.length) === key) {
        hit = index.ids[i];
        hits++;
      }
    }
    return hits === 1 ? hit : null;
  }

  // 只改写"指向本页且当前失效"的 ?id= 锚点，其余一律返回 null
  function repairAnchorHref(href, route, index) {
    if (!route || href.slice(0, 2) !== '#/') return null;
    var q = href.indexOf('?');
    if (q < 0) return null;
    if (safeDecode(href.slice(2, q)) !== route) return null;

    var params = href.slice(q + 1).split('&');
    var at = -1;
    for (var i = 0; i < params.length; i++) {
      if (params[i] === 'id' || params[i].indexOf('id=') === 0) {
        at = i;
        break;
      }
    }
    if (at < 0) return null;

    var eq = params[at].indexOf('=');
    var wanted = eq < 0 ? '' : safeDecode(params[at].slice(eq + 1));
    if (!wanted || document.getElementById(wanted)) return null;

    var real = resolveHeading(index, wanted);
    if (!real) return null;
    params[at] = 'id=' + encodeURIComponent(real);
    return href.slice(0, q + 1) + params.join('&');
  }

  // 跨页锚点只能在落地后修：目标页面的 DOM 此刻才存在。docsify 已经拿坏 id 滚过一次（滚不动），
  // 这里把地址里的 id 换成真实标题 id 并补一次定位。
  function repairCurrentAnchor(main) {
    var hash = String(location.hash || '');
    var q = hash.indexOf('?');
    if (q < 0) return;
    var params = hash.slice(q + 1).split('&');
    var at = -1;
    for (var i = 0; i < params.length; i++) {
      if (params[i].indexOf('id=') === 0) {
        at = i;
        break;
      }
    }
    if (at < 0) return;

    var wanted = safeDecode(params[at].slice(3));
    if (!wanted || document.getElementById(wanted)) return;

    var real = resolveHeading(headingIndex(main), wanted);
    var el = real ? document.getElementById(real) : null;
    if (!el) return;

    params[at] = 'id=' + encodeURIComponent(real);
    try {
      // replaceState 不产生历史记录，也不触发 hashchange，不会让 docsify 重渲染一遍
      history.replaceState(null, '', hash.slice(0, q + 1) + params.join('&'));
    } catch (e) {
      // 沙箱 iframe 里可能禁止改写地址，定位照做
    }
    el.scrollIntoView();
  }

  function repair() {
    var main = document.querySelector('.markdown-section');
    if (!main) return;
    var dir = currentDir();
    var route = routePath();
    var index = null; // 只有真遇到坏锚点才建，绝大多数页面一趟就过
    var links = main.querySelectorAll('a[href]');
    for (var i = 0; i < links.length; i++) {
      var href = links[i].getAttribute('href');
      if (!href) continue;
      var next = repairHref(href, dir) || href;
      var anchored = repairAnchorHref(next, route, index || (index = headingIndex(main)));
      if (anchored) next = anchored;
      if (next !== href) links[i].setAttribute('href', next);
    }
    repairCurrentAnchor(main);
  }

  window.DocsifyRelativeLinks = function (hook) {
    hook.mounted(repair);
    hook.doneEach(repair);
  };
})();
