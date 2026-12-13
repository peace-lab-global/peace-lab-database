/*!
 * 把正文里写成行内代码的文件名变成链接
 *
 * 本仓库用「行内代码列文件名」的方式做索引：laws/README.md 用 174 个 `xxx.md` 列出平铺的
 * 187 部法律，law-cases/INDEX.md 有 2582 个，law-cases/by-charge/README.md 有 19 个。
 * GitHub 与 docsify 都只把它渲染成不可点的 code，于是这几个最重要的索引页成了「看着像目录、
 * 一个都点不动」的文字墙——侧边栏虽然有全量树，但索引页的价值恰在于按主题排好的入口。
 *
 * 做法：按当前路由所在目录解析每个 `*.md`（含 ./ 与 ../ 写法），只有解析结果确实是库里
 * 已有的文档才加链接。判定「存在」的依据是自动生成的侧边栏链接集合：
 * scripts/build-site-index.py 收录 997/997 篇，所以它就是权威清单，不必另发一份索引。
 * 实测全库可解析 6410 处、解析不到 315 处（写错、已删、或只是举例），后者原样保留，
 * 因此这个插件不会引入任何死链。
 *
 * 不按「basename 全库唯一」收紧：那样会把绝大多数引用一起砍掉，而同名文件在别的目录也存在的
 * 歧义只有 12 处，且「同级优先」本来就是 Markdown 相对引用的通行解释。
 *
 * 依赖 doneEach 时侧边栏已渲染：docsify 的 compile() 等正文与侧边栏都渲染完才回调，
 * sidebar-tree.js 同样依赖这一点，原因见其文件头注释。
 *
 * 由 docs/index.html 通过 plugins 注册。
 */
(function () {
  'use strict';

  // 与 scripts/build-site-index.py 的 encode_link、_media/relative-links.js 保持一致：% 必须先替换
  function encodeLink(path) {
    return path.replace(/%/g, '%25').replace(/ /g, '%20').replace(/#/g, '%23').replace(/\?/g, '%3F');
  }

  function safeDecode(s) {
    try {
      return decodeURIComponent(s);
    } catch (e) {
      return null; // 孤立的 %，不猜
    }
  }

  function normalize(path) {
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
    return out.join('/');
  }

  // 当前文档所在目录，如 #/laws/uk/README -> "laws/uk/"
  function currentDir() {
    var hash = String(location.hash || '');
    if (hash.indexOf('#/') !== 0) return '';
    var raw = safeDecode(hash.slice(2).split(/[?#]/)[0]);
    if (raw === null) return '';
    var k = raw.lastIndexOf('/');
    return k < 0 ? '' : raw.slice(0, k + 1);
  }

  // 侧边栏链接就是全库路由清单（docsify 路由不带 .md 扩展名）
  function routeSet() {
    var routes = Object.create(null);
    var links = document.querySelectorAll('.sidebar-nav a[href^="#/"]');
    for (var i = 0; i < links.length; i++) {
      var p = safeDecode(links[i].getAttribute('href').slice(2).split(/[?#]/)[0]);
      if (p) routes[p] = 1;
    }
    return routes;
  }

  function targetOf(text, dir, routes) {
    if (text.length < 4 || text.slice(-3) !== '.md' || text.indexOf('\n') >= 0) return null;
    if (text.charAt(0) === '/') return null; // 根相对写法在本仓库没有约定，不做猜测
    var resolved = normalize(dir + text);
    if (resolved.length <= 3) return null;
    var route = resolved.slice(0, -3); // 去掉 .md
    return routes[route] ? route : null;
  }

  function linkify() {
    var main = document.querySelector('.markdown-section');
    if (!main) return;
    var routes = routeSet();
    var dir = currentDir();
    var codes = main.querySelectorAll('code');
    for (var i = 0; i < codes.length; i++) {
      var code = codes[i];
      if (code.closest('a') || code.closest('pre')) continue;
      var route = targetOf((code.textContent || '').trim(), dir, routes);
      if (route === null) continue;
      var link = document.createElement('a');
      link.setAttribute('href', '#/' + encodeLink(route));
      code.parentNode.insertBefore(link, code);
      link.appendChild(code);
    }
  }

  window.DocsifyFilenameLinks = function (hook) {
    hook.doneEach(linkify);
  };
})();
