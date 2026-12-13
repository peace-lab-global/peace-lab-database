/*!
 * 侧边栏树折叠
 *
 * scripts/build-site-index.py 生成的 _sidebar.md 是全量树（997 篇、1167 个条目），
 * 全部展开后侧边栏成了一堵滚不到底的链接墙，找不到当前模块在哪。docsify 核心没有
 * 折叠能力（.sidebar li.collapse .app-sub-sidebar 那条规则只服务于 subMaxLevel 自动
 * 生成的目录，对 Markdown 手写/生成的嵌套 ul 无效），所以在这里自己补。
 *
 * 规则：带子树的条目默认收起，只把当前文档所在的那条分支展开；点条目名切换。
 * 侧边栏每次路由都会被 docsify 重绘，因此状态不持久化——重绘后按当前路由重算，
 * 好处是切到任何文档都能立刻在树里看到它的位置。
 *
 * docsify 只在路由命中某个链接时才给它加 li.active，因此 #/labor-law/ 这类目录路由
 * （点击目录链接、或手输模块路径进来）没有 active。此时按路由前缀取该目录下第一个
 * 条目当作锚点，否则整棵树收起、读者失去位置。
 *
 * 由 docs/index.html 通过 plugins 注册，只挂 doneEach。未命中路由（404）上侧边栏
 * 是否还存在取决于 index.html 里的 notFoundPage 与 alias，原因见文件末尾注释。
 */
(function () {
  'use strict';

  function hasSubtree(li) {
    return !!li.querySelector(':scope > ul');
  }

  // 侧边栏里的 href 保留原始汉字（空格被编码），location.hash 里汉字被编码，
  // 两边都解码后才能比较；非法百分号序列按原样处理
  function decode(s) {
    try {
      return decodeURIComponent(s);
    } catch (e) {
      return s;
    }
  }

  // 当前路由所在的目录候选，均以 / 结尾，从最具体到最宽
  function routeDirs() {
    var h = location.hash || '';
    var q = h.indexOf('?');
    if (q >= 0) h = h.slice(0, q);
    h = decode(h.replace(/^#/, ''));
    if (!h || h === '/') return [];
    var i = h.lastIndexOf('/');
    if (i <= 0) return [];
    var dirs = [];
    // 路由本身可能就是一个目录（404 后由 search.js 渲染成目录清单），
    // 而 docsify 有时会吃掉结尾的斜杠，所以先按「路由即目录」找，再退回上一级
    if (h.charAt(h.length - 1) !== '/') dirs.push(h + '/');
    dirs.push(h.slice(0, i + 1));
    return dirs;
  }

  function anchorFor(nav, active) {
    if (active) return active;
    var dirs = routeDirs();
    var links = nav.querySelectorAll('a');
    for (var d = 0; d < dirs.length; d++) {
      for (var i = 0; i < links.length; i++) {
        var href = decode(links[i].getAttribute('href') || '');
        if (href.indexOf('#') === 0) href = href.slice(1);
        if (href.indexOf(dirs[d]) === 0) return links[i].parentNode.closest('li');
      }
    }
    return null;
  }

  function fold(nav) {
    var anchor = anchorFor(nav, nav.querySelector('li.active'));
    var path = [];
    for (var li = anchor; li && li !== nav; li = li.parentNode.closest('li')) path.push(li);

    var items = nav.querySelectorAll('li');
    for (var i = 0; i < items.length; i++) {
      var node = items[i];
      if (!hasSubtree(node)) continue;
      node.classList.add('st-branch');
      // 当前文档的祖先一律展开，其余回到收起，避免上一次点开的分支越攒越多
      node.classList.toggle('open', path.indexOf(node) >= 0);
    }
    reveal(anchor);
  }

  // 深路径下锚点会落在侧边栏可视区外，把它滚进来，否则树展开也看不见
  function reveal(anchor) {
    var box = document.querySelector('.sidebar');
    if (!box || !anchor) return;
    var r = anchor.getBoundingClientRect();
    var b = box.getBoundingClientRect();
    if (r.top < b.top || r.bottom > b.bottom) {
      box.scrollTop += r.top - b.top - (box.clientHeight - r.height) / 2;
    }
  }

  // 事件挂在 .sidebar 上：它只渲染一次，内部的 .sidebar-nav 每次路由都被换掉
  function bind(sidebar) {
    if (sidebar.dataset.stBound) return;
    sidebar.dataset.stBound = '1';
    sidebar.addEventListener('click', function (e) {
      if (e.target.closest('a')) return; // 链接交给 docsify 导航
      var li = e.target.closest('li');
      if (!li || !li.classList.contains('st-branch')) return;
      li.classList.toggle('open');
    });
  }

  function redraw() {
    var nav = document.querySelector('.sidebar-nav');
    if (!nav) return false;
    var sidebar = document.querySelector('.sidebar');
    if (sidebar) bind(sidebar);
    if (!nav.querySelector('li')) return false;
    fold(nav);
    return true;
  }

  /*
   * 只挂 doneEach 就够，但这一点依赖 index.html 的两项配置：
   *
   * - notFoundPage：docsify 的 _renderMain 在正文为空时直接 return，既不调用侧边栏
   *   加载器也不触发 doneEach，未命中的路由于是连导航一起失去（docs/_404.md 就是
   *   为了让它有正文）；
   * - alias：404 分支交给侧边栏加载器的是 router.getFile(path) 得到的绝对 URL
   *   （正常分支交的是路由路径），加载器从它逐级上溯拼出的每一跳都是 404，而它
   *   只在取成功时才回调渲染。别名把任意前缀收敛到唯一一份 _sidebar.md，第一跳即命中。
   */
  window.DocsifySidebarTree = function (hook) {
    hook.doneEach(redraw);
  };
})();
