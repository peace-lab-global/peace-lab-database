/*!
 * 全量搜索（预建索引）
 *
 * 取代 docsify 自带搜索插件：后者在首次输入时把 search.paths 中每个文档抓进浏览器建索引，
 * 本库 997 个文档共 17.9 MB，全量不可用；且其分词按非字母字符切，中文整句成一个 token。
 * 这里改为一次拉取 docs/_search.json（约 1.2 MB gzip），用 CJK 二元组 + 拉丁词检索。
 *
 * 由 docs/index.html 通过 plugins 注册。
 */
(function () {
  'use strict';

  var INDEX_URL = '_search.json';
  var MAX_RESULTS = 40;
  var LATIN_RE = /[a-z0-9_§]{2,}/g;
  var LATIN_KEY_RE = /^[a-z0-9_§]+$/;
  // 拉丁词精确落空时的前缀扩展参数，见 expandLatin()
  var PREFIX_MIN = 4;        // 3 个字母的前缀（"the"、"act"）会捞回一堆不相关词形
  var PREFIX_MAX = 8;        // 一次查询词最多借用 8 个近邻词形
  var PREFIX_SCAN_MAX = 4000;
  var PREFIX_DISCOUNT = 0.3; // 词形相近不等于同一概念，权重打折以免盖过精确命中

  var index = null;       // {v, docs, terms}
  var loading = null;     // Promise
  var lastQuery = '';
  var hotkeyBound = false;

  function isCJK(ch) {
    return (ch >= '\u3400' && ch <= '\u4dbf') || (ch >= '\u4e00' && ch <= '\u9fff');
  }

  function tokenize(text) {
    var terms = [];
    var seen = {};
    var latin = text.toLowerCase().match(LATIN_RE);
    if (latin) {
      for (var i = 0; i < latin.length; i++) {
        if (!seen[latin[i]]) { seen[latin[i]] = 1; terms.push(latin[i]); }
      }
    }
    var run = [];
    function flush() {
      if (!run.length) return;
      if (run.length === 1) {
        var u = '#' + run[0];
        if (!seen[u]) { seen[u] = 1; terms.push(u); }
      } else {
        for (var j = 0; j + 1 < run.length; j++) {
          var bg = run[j] + run[j + 1];
          if (!seen[bg]) { seen[bg] = 1; terms.push(bg); }
        }
        for (var k = 0; k < run.length; k++) {
          var uni = '#' + run[k];
          if (!seen[uni]) { seen[uni] = 1; terms.push(uni); }
        }
      }
      run = [];
    }
    for (var c = 0; c < text.length; c++) {
      if (isCJK(text[c])) run.push(text[c]); else flush();
    }
    flush();
    return terms;
  }

  function loadIndex() {
    if (index) return Promise.resolve(index);
    if (!loading) {
      loading = fetch(INDEX_URL).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      }).then(function (data) {
        index = data;
        return data;
      }).catch(function (err) {
        loading = null;
        throw err;
      });
    }
    return loading;
  }

  /*
   * 索引按整词切（LATIN_RE），所以 withhold / taxa / cryptogra 这类词形在英文法条库里
   * 会直接返回"未找到"，而 withholding、taxable、cryptography 明明在几百篇文档里——
   * 读者搜的是词干而不是单词，这是检索型知识库最常见的假阴性。
   * 精确命中存在时不动原排序；只在精确落空时按前缀借近邻词形。
   * 排序键表首次需要时才建（中文查询永远走不到这里），避免给冷启动再加一次 19 万键排序。
   */
  var latinKeys = null;

  function prefixTerms(prefix) {
    if (!latinKeys) {
      latinKeys = Object.keys(index.terms).filter(function (k) {
        return LATIN_KEY_RE.test(k);
      }).sort();
    }
    var lo = 0, hi = latinKeys.length;
    while (lo < hi) {
      var mid = (lo + hi) >> 1;
      if (latinKeys[mid] < prefix) lo = mid + 1; else hi = mid;
    }
    var found = [];
    for (var i = lo, n = 0; i < latinKeys.length && n < PREFIX_SCAN_MAX; i++, n++) {
      var key = latinKeys[i];
      if (key.slice(0, prefix.length) !== prefix) break;
      var list = index.terms[key];
      if (list && list.length) found.push({ term: key, list: list });
    }
    // 最常用的词形最可能是读者想要的：withho → withholding 而不是 withholar
    found.sort(function (a, b) { return b.list.length - a.list.length || (a.term < b.term ? -1 : 1); });
    return found.slice(0, PREFIX_MAX);
  }

  function search(q) {
    var docs = index.docs;
    var terms = index.terms;
    var queryTerms = tokenize(q);
    if (!queryTerms.length) return [];

    /*
     * 每个查询词一组候选：精确词形权重 1，前缀借来的近邻词形打折。同组内一篇文档
     * 只算一次命中，取该组里权重最高的那个词形计分——否则 withhold 扩展出的 8 个
     * 词形会把 hits 从 1 撑成 9，coverage（几个查询词命中）就失真了。
     */
    var groups = [];
    for (var i = 0; i < queryTerms.length; i++) {
      var qt = queryTerms[i];
      var exact = terms[qt];
      var alt = [];
      if (exact && exact.length) {
        alt.push({ list: exact, w: 1 + Math.log(docs.length / exact.length) });
      } else if (qt.length >= PREFIX_MIN && LATIN_KEY_RE.test(qt)) {
        var near = prefixTerms(qt);
        for (var ni = 0; ni < near.length; ni++) {
          alt.push({
            list: near[ni].list,
            w: (1 + Math.log(docs.length / near[ni].list.length)) * PREFIX_DISCOUNT
          });
        }
      }
      if (alt.length) groups.push(alt);
    }

    var norm = q.toLowerCase().trim();
    var scores = {};
    function add(id, w) {
      var s = scores[id] || (scores[id] = { hits: 0, score: 0 });
      s.hits++;
      s.score += w;
    }
    if (groups.length) {
      for (var gi = 0; gi < groups.length; gi++) {
        var cand = groups[gi];
        if (cand.length === 1) {
          var only = cand[0];
          for (var oi = 0; oi < only.list.length; oi++) add(only.list[oi], only.w);
          continue;
        }
        var best = {};
        for (var ci = 0; ci < cand.length; ci++) {
          var a = cand[ci];
          for (var di = 0; di < a.list.length; di++) {
            var id = a.list[di];
            if (!(id in best) || best[id] < a.w) best[id] = a.w;
          }
        }
        for (var bk in best) add(Number(bk), best[bk]);
      }
    }
    // 标题/目录命中：直接子串匹配，权重最高，保证精确查询排在前面
    for (var d = 0; d < docs.length; d++) {
      var doc = docs[d];
      var boost = 0;
      if (norm && doc.t && doc.t.toLowerCase().indexOf(norm) >= 0) boost += 60;
      if (norm && doc.h) {
        for (var hj = 0; hj < doc.h.length; hj++) {
          if (doc.h[hj].toLowerCase().indexOf(norm) >= 0) { boost += 18; break; }
        }
      }
      if (boost) {
        var cur = scores[d] || (scores[d] = { hits: 0, score: 0 });
        cur.hits = queryTerms.length;
        cur.score += boost;
      }
    }

    var total = queryTerms.length || 1;
    var out = [];
    for (var key in scores) {
      var idx = Number(key);
      var rec = scores[key];
      out.push({ i: idx, coverage: rec.hits / total, score: rec.score });
    }
    out.sort(function (a, b) {
      return b.coverage - a.coverage || b.score - a.score ||
        a.i - b.i;
    });
    return out.slice(0, MAX_RESULTS);
  }

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function highlight(text, q) {
    var s = String(text == null ? '' : text);
    var needle = String(q == null ? '' : q).trim();
    if (!needle || needle.length > 30) return esc(s);
    var re = new RegExp(needle.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi');
    /*
     * 先分段再转义，而不是转义完再在高亮串上找关键词：后者会在 &amp;、&quot;
     * 这类实体的字面文本里命中（搜 "amp" 就能把 &amp; 从中间劈开），渲染出残缺的
     * 引号。分段后每个片段独立转义，<mark> 永远由代码自己拼出来。
     */
    var out = '';
    var at = 0;
    var m;
    while ((m = re.exec(s))) {
      out += esc(s.slice(at, m.index)) + '<mark>' + esc(m[0]) + '</mark>';
      at = m.index + m[0].length;
    }
    return out + esc(s.slice(at));
  }

  function repoBase() {
    return String((window.$docsify && window.$docsify.repo) || '').replace(/\/+$/, '');
  }

  /*
   * 空结果必须交代搜索边界。索引只吃到正文前 cap 字（见 build-site-index.py 的
   * SEARCH_BODY_CHARS），长文档的后半部分不在其中；不说清楚，用户读到的是
   * "库里没有"，而真相是"这里搜不到"——对法条这类长文档正是最常见的假阴性。
   */
  function emptyHtml(q) {
    var cap = index && index.cap;
    var html = '<div class="ss-empty">未找到与「' + esc(q) + '」相关的文档';
    if (cap) {
      var span = cap >= 10000 ? Math.round(cap / 10000) + ' 万字' : Math.round(cap / 1000) + ' 千字';
      var base = repoBase();
      html += '<p class="ss-empty-note">搜索覆盖每篇文档的标题、小标题与正文前 ' + span +
        '，更长的正文不在其中。可以换左侧目录树逐层定位';
      if (base) {
        html += '，或<a href="' + esc(base + '/search?q=' + encodeURIComponent(q) + '&type=code') +
          '" target="_blank" rel="noopener noreferrer">到 GitHub 全文检索</a>';
      }
      html += '。</p>';
    }
    return html + '</div>';
  }

  /*
   * 索引里的摘要最长 180 字，列表只显示前 90 字。不能直接 slice：硬切会停在词中间
   * （"…under section 14(1) wher"），读者会以为是文档本身写坏了，而不是列表在截断。
   * 先回退到最近的句读或空格再切，末尾补省略号表示"正文还有"；回退不超过四成宽度，
   * 免得为了一个逗号把整条摘要砍没。
   */
  var SNIP_LEN = 90;
  var SNIP_BREAK = /[\s,;:!?、。，；：！？]/;

  function clip(text) {
    var s = String(text == null ? '' : text);
    if (s.length <= SNIP_LEN) return s;
    var cut = s.slice(0, SNIP_LEN);
    for (var i = cut.length - 1; i >= SNIP_LEN * 0.6; i--) {
      if (SNIP_BREAK.test(cut[i])) {
        return cut.slice(0, i + 1).replace(/[\s,;:!?、。，；：！？]+$/, '') + '…';
      }
    }
    return cut + '…';
  }

  function resultsHtml(hits, q) {
    if (!hits.length) {
      return emptyHtml(q);
    }
    var html = '';
    for (var i = 0; i < hits.length; i++) {
      var doc = index.docs[hits[i].i];
      var path = doc.p.replace(/\.md$/, '');
      html +=
        '<a class="ss-item' + (i === 0 ? ' is-active' : '') + '" href="#/' + encodeURI(path) + '" data-i="' + i + '">' +
        '<span class="ss-title">' + highlight(doc.t, q) + '</span>' +
        '<span class="ss-meta">' + esc(doc.l || doc.m || '文档') + ' · ' + esc(path) + '</span>' +
        (doc.s ? '<span class="ss-snip">' + highlight(clip(doc.s), q) + '</span>' : '') +
        '</a>';
    }
    return html + '<div class="ss-foot">共 ' + hits.length + ' 条结果</div>';
  }

  function mount(sidebar) {
    var box = document.createElement('div');
    box.className = 'site-search';
    box.innerHTML =
      '<div class="ss-field">' +
      '<input type="search" class="ss-input" placeholder="搜索全部文档" autocomplete="off" spellcheck="false" aria-label="搜索">' +
      '<kbd class="ss-kbd">⌘K</kbd>' +
      '</div>' +
      '<div class="ss-results" hidden></div>';
    sidebar.insertBefore(box, sidebar.firstChild);

    var input = box.querySelector('.ss-input');
    var panel = box.querySelector('.ss-results');
    if (lastQuery) { input.value = lastQuery; run(lastQuery); }

    function setActive(el) {
      var prev = panel.querySelector('.is-active');
      if (prev) prev.classList.remove('is-active');
      if (el) el.classList.add('is-active');
    }

    function run(q) {
      lastQuery = q;
      if (!q.trim()) { panel.hidden = true; panel.innerHTML = ''; return; }
      panel.hidden = false;
      loadIndex().then(function () {
        if (input.value.trim() !== q.trim()) return;
        panel.innerHTML = resultsHtml(search(q), q);
      }).catch(function (err) {
        panel.innerHTML = '<div class="ss-empty">索引加载失败：' + esc(err.message) + '</div>';
      });
    }

    var timer = null;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      var q = input.value;
      timer = setTimeout(function () { run(q); }, 120);
    });
    // 选中一条结果就收起面板。.site-search 挂在 .sidebar 上，不随 .sidebar-nav
    // 一起重建，所以跳进文档后旧结果会一直盖着侧边栏，直到用户手动 Escape。
    // lastQuery 也要清，否则下一次侧边栏整体重绘时 mount() 会把它原样恢复。
    // 只隐藏、不清空 panel：Enter 走的是 a.click()，同一轮派发里把链接摘出 DOM
    // 会让浏览器放弃这次跳转。内容留给下一次输入覆盖。
    panel.addEventListener('click', function (e) {
      if (!e.target.closest('.ss-item')) return;
      clearTimeout(timer); // 输入后 120ms 内就点中的话，别让用户看不到查询被清掉又被填回来
      lastQuery = '';
      input.value = '';
      input.blur();
      panel.hidden = true;
    });
    input.addEventListener('keydown', function (e) {
      var items = Array.prototype.slice.call(panel.querySelectorAll('.ss-item'));
      if (!items.length) return;
      var cur = panel.querySelector('.is-active');
      var pos = items.indexOf(cur);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        var next = e.key === 'ArrowDown'
          ? items[Math.min(items.length - 1, pos + 1)]
          : items[Math.max(0, pos - 1)];
        setActive(next);
        if (next.scrollIntoView) next.scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        e.preventDefault();
        (cur || items[0]).click();
      } else if (e.key === 'Escape') {
        input.value = '';
        run('');
      }
    });

    if (!hotkeyBound) {
      hotkeyBound = true;
      document.addEventListener('keydown', function (e) {
        if ((e.metaKey || e.ctrlKey) && String(e.key).toLowerCase() === 'k') {
          var field = document.querySelector('.site-search .ss-input');
          if (field) {
            e.preventDefault();
            field.focus();
            field.select();
          }
        }
      });
    }
  }

  /*
   * 目录路由兜底。
   *
   * 正文里大量 `[02-刑事](./02-刑事/)` 这类目录链接在 GitHub 上渲染成文件夹清单，
   * 但 docsify 只会去找该目录的 README.md，没有就 404。与其为 36 个目录手写内容页
   * （等于往法律知识库里掺非事实性文本），不如用已生成的 _search.json 现场列出该目录
   * 的文档与子目录，两个入口的行为就一致了。
   */
  var ORDER_PREFIX_RE = /^(\d+)[\-_.．\s]+(.*)$/;
  var UNNUMBERED = 1e9;

  function displayDir(name) {
    var m = ORDER_PREFIX_RE.exec(name);
    return m ? m[2] : name;
  }

  function orderRank(name) {
    var m = ORDER_PREFIX_RE.exec(name);
    return m ? Number(m[1]) : UNNUMBERED;
  }

  function byOrder(a, b) {
    return orderRank(a) - orderRank(b) || (a < b ? -1 : a > b ? 1 : 0);
  }

  function moduleLabel(m) {
    if (!moduleLabel.map) {
      moduleLabel.map = {};
      for (var i = 0; i < index.docs.length; i++) {
        var d = index.docs[i];
        if (d.m && d.l && moduleLabel.map[d.m] == null) moduleLabel.map[d.m] = d.l;
      }
    }
    return moduleLabel.map[m] || displayDir(m);
  }

  // 当前路由若对应一个目录（docsify 取 README 失败才会走到这里），返回其前缀
  function dirPrefix() {
    var hash = String(location.hash || '');
    if (hash.indexOf('#/') !== 0) return '';
    var raw = hash.slice(2).split('?')[0];
    try { raw = decodeURIComponent(raw); } catch (e) { /* 保留原样 */ }
    raw = raw.replace(/^\/+/, '');
    if (!raw || /\.md$/i.test(raw)) return '';
    return raw.replace(/\/+$/, '') + '/';
  }

  function href(path) {
    return '#/' + encodeURI(path.replace(/\.md$/, ''));
  }

  function dirListingHtml(prefix) {
    var docs = index.docs;
    var files = [];
    var subs = {};
    for (var i = 0; i < docs.length; i++) {
      var p = docs[i].p;
      if (p.slice(0, prefix.length) !== prefix) continue;
      var rest = p.slice(prefix.length);
      var k = rest.indexOf('/');
      if (k < 0) {
        files.push({ name: rest, i: i });
      } else {
        var name = rest.slice(0, k);
        var g = subs[name] || (subs[name] = { count: 0 });
        g.count++;
      }
    }
    if (!files.length && !Object.keys(subs).length) return '';

    var segs = prefix.replace(/\/$/, '').split('/');
    var html = '<div class="ss-dir">';
    html += '<h1>' + esc(displayDir(segs[segs.length - 1])) + '</h1>';

    var crumb = '<a href="#/README">首页</a>';
    for (var s = 0; s < segs.length; s++) {
      var acc = segs.slice(0, s + 1).join('/') + '/';
      var label = s === 0 ? moduleLabel(segs[s]) : esc(displayDir(segs[s]));
      crumb += ' / ' + (s === segs.length - 1 ? label : '<a href="#/' + encodeURI(acc) + '">' + label + '</a>');
    }
    html += '<p class="ss-dir-crumb">' + crumb + '</p>';

    html += '<ul class="ss-dir-list">';
    files.sort(function (a, b) { return byOrder(a.name, b.name); });
    for (var f = 0; f < files.length; f++) {
      var doc = docs[files[f].i];
      html +=
        '<li><a href="' + href(doc.p) + '">' + esc(doc.t || displayDir(files[f].name)) + '</a>' +
        '<span class="ss-dir-path">' + esc(files[f].name.replace(/\.md$/i, '')) + '</span></li>';
    }
    html += '</ul>';

    var subNames = Object.keys(subs).sort(byOrder);
    if (subNames.length) {
      html += '<h2>子目录</h2><ul class="ss-dir-list">';
      for (var n = 0; n < subNames.length; n++) {
        var sub = subNames[n];
        html +=
          '<li><a href="#/' + encodeURI(prefix + sub) + '/">' + esc(displayDir(sub)) + '</a>' +
          '<span class="ss-dir-path">' + subs[sub].count + ' 篇</span></li>';
      }
      html += '</ul>';
    }

    var repo = repoBase();
    if (repo) {
      // 整条 URL 拼好再转义：encodeURI 不动 & 和引号，先 esc 前段再贴后段会把
      // 目录名里的 & 留在属性里当实体起始
      html += '<p class="ss-dir-github"><a href="' +
        esc(repo + '/tree/main/' + encodeURI(prefix)) +
        '" target="_blank" rel="noopener noreferrer">在 GitHub 查看此目录</a></p>';
    }
    return html + '</div>';
  }

  window.DocsifySiteSearch = function (hook) {
    // 侧边栏每次路由渲染都会被替换，因此每次渲染后补挂搜索框
    function sync() {
      var sidebar = document.querySelector('.sidebar');
      if (sidebar && !sidebar.querySelector('.site-search')) mount(sidebar);
    }

    /*
     * 404 正文的判定与目录清单兜底。
     *
     * 未命中的路由有两种正文：docs/_404.md 那份页面（正常情况，见 index.html 里
     * notFoundPage 的注释），以及该页面也取不到时 docsify 自己写的裸标题。两者的
     * 一级标题都以 404 开头，而目录清单以目录名开头，据此区分即可，不会自激。
     *
     * 这一步只能盯内容区：docsify 把 404 正文写进来排在 doneEach 之后（且裸标题
     * 那条路径根本不会触发 doneEach），钩子拦不住。
     */
    var softened = '';

    function is404Body(main) {
      var h = main.firstElementChild;
      return !!h && h.tagName === 'H1' &&
        (h.textContent || '').trim().indexOf('404') === 0;
    }

    function soften404() {
      var main = document.querySelector('.markdown-section');
      if (!main || !is404Body(main)) {
        softened = '';
        return;
      }
      var prefix = dirPrefix();
      if (!prefix) return; // 普通文档路由：_404.md 就是正确的页面，留着
      if (softened === prefix) return; // 索引未到位前内容区会被改动多次
      softened = prefix;
      loadIndex().then(function () {
        // 索引是异步拉的，期间用户可能已经切走，别把别人的页面盖掉
        var node = document.querySelector('.markdown-section');
        if (dirPrefix() !== prefix || !node || !is404Body(node)) return;
        var listing = dirListingHtml(prefix);
        if (listing) node.innerHTML = listing;
      }).catch(function () { /* 没有索引就保留 _404.md */ });
    }

    var observed = null;

    function watchMain() {
      var main = document.querySelector('.markdown-section');
      if (!main || main === observed) return;
      observed = main;
      new MutationObserver(soften404).observe(main, {
        childList: true,
        characterData: true,
        subtree: true,
      });
    }

    hook.mounted(function () { sync(); watchMain(); soften404(); });
    hook.doneEach(function () { sync(); watchMain(); soften404(); });
  };
})();
