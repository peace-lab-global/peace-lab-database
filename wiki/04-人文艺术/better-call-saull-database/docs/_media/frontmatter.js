/*!
 * 法规元数据卡片
 *
 * docsify v4 不解析 YAML frontmatter，284 篇带元数据的文档会把 --- 到 --- 原样渲染成正文。
 * 这里在编译前剥掉 frontmatter，编译后把关键字段渲染成文档顶部的元数据表格，其余字段隐藏。
 *
 * 顺带修正一级标题：docx 转出的法规正文常用「**标题**」独占一行，而不是 markdown 标题
 * （laws/ 294 篇里 185 篇如此），页面上没有 h1，卡片只能顶在最前并把标题重复一遍。
 * 编译前把这样一行提升为 # 标题，让它和其他文档一样先出 h1、再出卡片。
 *
 * 由 docs/index.html 通过 plugins 注册。
 */
(function () {
  'use strict';

  var FM_RE = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/;

  // 展示顺序与中文标签，未列出的字段不显示
  var FIELDS = [
    ['title', '标题'],
    ['author', '制定机关'],
    ['publication_date', '公布日期'],
    ['effective_date', '生效日期'],
    ['status', '时效性'],
    ['group', '效力级别'],
    ['categories', '分类'],
    ['version', '版本'],
    ['case_number', '案号'],
    ['case_id', '案例编号'],
    ['court', '审理法院'],
    ['judgment_date', '裁判日期'],
    ['discipline', '学科'],
    ['difficulty', '难度'],
    ['jurisdiction', '法域'],
    ['source', '来源'],
    ['source_code', '来源'],
    ['keywords', '关键词'],
    ['tags', '标签']
  ];

  // 只在日期字段里认作"没有值"的占位写法
  var DATE_KEYS = ['publication_date', 'effective_date', 'judgment_date'];
  var PLACEHOLDER_RE = /^(?:pending|tbd|待定|unknown|n\/a|none|-+|\?+)$/i;

  function esc(s) {
    return String(s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  // 轻量 YAML：仅支持 `key: value` 与 `key:` + `- item` 两种形态
  function parse(text) {
    var out = {};
    var key = null;
    var lines = text.split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var line = lines[i];
      if (!line || /^\s*#/.test(line)) continue;
      var item = /^\s*-\s+(.*)$/.exec(line);
      if (item && key) {
        if (!Array.isArray(out[key])) out[key] = [];
        out[key].push(item[1].trim().replace(/^['"]|['"]$/g, ''));
        continue;
      }
      if (/^\s/.test(line)) continue;
      var kv = /^([^:]+):\s*(.*)$/.exec(line);
      if (!kv) continue;
      key = kv[1].trim();
      var v = kv[2].trim().replace(/^['"]|['"]$/g, '');
      if (!v) {
        out[key] = [];
      } else if (/^\[.*\]$/.test(v)) {
        out[key] = v.slice(1, -1).split(',').map(function (x) {
          return x.trim().replace(/^['"]|['"]$/g, '');
        }).filter(Boolean);
      } else {
        out[key] = v;
      }
    }
    return out;
  }

  // 正文首行是一整行粗体、且与 frontmatter 标题完全一致时，提升为一级标题。
  // 要求完全一致，是为了不把正文里作为强调使用的粗体当成标题。
  var LEAD_BOLD_RE = /^[ \t\r\n]*\*\*([^*\r\n]+?)\*\*[ \t]*\r?\n/;
  var H1_RE = /^# /m;

  function promoteTitle(body, fm) {
    var title = typeof fm.title === 'string' ? fm.title.trim() : '';
    if (!title || H1_RE.test(body)) return body;
    var m = LEAD_BOLD_RE.exec(body);
    if (!m || m[1].trim() !== title) return body;
    return '# ' + title + '\n\n' + body.slice(m[0].length);
  }

  function renderCard(fm, titleShown) {
    var rows = [];
    for (var i = 0; i < FIELDS.length; i++) {
      var key = FIELDS[i][0];
      var val = fm[key];
      if (Array.isArray(val)) val = val.filter(Boolean).join('、');
      if (typeof val === 'string') val = val.trim();
      if (!val) continue;
      // 88 篇抓取来的法条日期字段全是 'pending'，连着两行 "pending" 只是噪音。
      // 只吞日期占位：status 的"待补充正文"是有用信号（正文系抓取原文、未经校订），保留。
      if (DATE_KEYS.indexOf(key) >= 0 && PLACEHOLDER_RE.test(String(val))) continue;
      // 标题已是页面 h1 时不再重复一行
      if (key === 'title' && titleShown) continue;
      rows.push(
        '<tr><th>' + esc(FIELDS[i][1]) + '</th><td>' + esc(val) + '</td></tr>'
      );
    }
    if (!rows.length) return '';
    return '<table class="fm-card">' + rows.join('') + '</table>';
  }

  // 一级标题里的纯文本，用来判断卡片是否重复了标题
  function h1Plain(m) {
    if (!m) return '';
    return m[0]
      .replace(/^<h1[^>]*>|<\/h1>$/g, '')
      .replace(/<[^>]*>/g, '')
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'")
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&amp;/g, '&')
      .trim();
  }

  window.DocsifyFrontmatterCard = function (hook) {
    // docsify 对正文、侧边栏、封面分别调用 beforeEach/afterEach，且编译是同步的，
    // 因此用 FIFO 队列配对，避免单槽状态被并发编译覆盖。
    var queue = [];

    hook.beforeEach(function (md, next) {
      var m = FM_RE.exec(md);
      if (!m) {
        queue.push(null);
        next(md);
        return;
      }
      var fm = parse(m[1]);
      queue.push(fm);
      next(promoteTitle(md.slice(m[0].length), fm));
    });

    hook.afterEach(function (html, next) {
      var fm = queue.length ? queue.shift() : null;
      if (!fm) {
        next(html);
        return;
      }
      var m = /<h1[^>]*>[\s\S]*?<\/h1>/.exec(html);
      var card = renderCard(fm, h1Plain(m) === String(fm.title || '').trim());
      if (!card) {
        next(html);
        return;
      }
      // 放在一级标题之后；无标题则置于文首
      if (m) {
        next(html.slice(0, m.index + m[0].length) + card + html.slice(m.index + m[0].length));
      } else {
        next(card + html);
      }
    });
  };
})();
