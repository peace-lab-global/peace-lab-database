#!/usr/bin/env python3
"""孤独读者 · 知识库在线阅读站生成器（打包 SPA 版）。

整站只产出十余个文件：一个 index.html 外壳 + assets/ 下的 reader.css、
reader.js、nav.json、search.json，以及按体积切分的正文分块 c-<i>.json。
页面在浏览器端按 hash 路由即时渲染：

    #/            首页
    #/d/<rel>     文档（rel 为 Markdown 相对路径）
    #/i/<dir>     目录索引

    python3 library/build.py           # 全量构建（总是先清空 dist）
"""

from __future__ import annotations

import argparse
import html
import json
import os
import posixpath
import re
import shutil
import sys
import time
from urllib.parse import quote, unquote

try:
    import markdown
    from markdown.extensions.toc import TocExtension
except ImportError:
    sys.exit("缺少 markdown 包:  pip3 install markdown")

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
DIST = os.path.join(HERE, "dist")
ASSETS_SRC = os.path.join(HERE, "assets")

GTM_URL = "https://tsgc1mdn15vl.meoo.fun/GTM/products/lonely-reader-database/index.html"
SITE_NAME = "孤独读者 · 知识库"
SITE_TAGLINE = "文学院课程体系 · 全库文档在线阅读"
EXCLUDE_DIRS = {"GTM", "library", "node_modules", "__pycache__"}
CHUNK_BYTES = 4_000_000

DIGITS_RE = re.compile(r"(\d+)")
FM_RE = re.compile(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n?", re.S)
FENCE_RE = re.compile(r"^\s*(?:```|~~~)")
H1_RE = re.compile(r"^#\s+(.+?)\s*$")
HREF_RE = re.compile(r'(href=")([^"]*)(")')
WIKI_RE = re.compile(r"\[\[([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]")
CJK_RE = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")
LATIN_RE = re.compile(r"[A-Za-z0-9]+")
SKIP_HREF = ("http://", "https://", "mailto:", "tel:", "#", "data:", "javascript:", "/")

# 首帧防闪烁：head 内联脚本，先恢复已保存的深色主题，再给 <html> 打路由标记
BOOT_JS = (
    "<script>(function(){var r=document.documentElement;"
    "try{if(localStorage.getItem('theme')==='dark')r.dataset.theme='dark';}catch(e){}"
    "var h=location.hash;"
    'if(h.indexOf("#/d/")===0)r.className="boot-doc";'
    'else if(h.indexOf("#/i/")===0)r.className="boot-dir";})();</script>'
)

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="9" fill="#131009"/>
<rect x="4.5" y="4.5" width="55" height="55" rx="6" fill="none" stroke="#cb4126" stroke-width="3"/>
<text x="32" y="46" font-size="34" text-anchor="middle" fill="#efe6d3" font-family="Songti SC, Noto Serif SC, serif">孤</text>
</svg>
"""


# ── 基础工具 ────────────────────────────────────────────────

def natural_key(s):
    return [int(t) if t.isdigit() else t for t in DIGITS_RE.split(s)]


def esc(text):
    return html.escape(str(text))


def fmt_int(n):
    return f"{n:,}"


def fmt_chars(n):
    if n >= 10000:
        return f"{n / 10000:.1f} 万字"
    return f"{n} 字"


def strip_ext(name):
    return name[:-3] if name.lower().endswith(".md") else name


def clean_title(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*_`~]+", "", text).strip()


def cjk_slugify(value, separator):
    out = []
    for ch in value:
        if ch.isalnum():
            out.append(ch)
        elif out and out[-1] != separator:
            out.append(separator)
    slug = "".join(out).strip(separator)
    return slug or "section"


def write_file(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def jdump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def doc_route(rel):
    return "#/d/" + quote(rel, safe="/")


def dir_route(rel):
    if not rel:
        return "#/"
    return "#/i/" + quote(rel, safe="/")


# ── 扫描与解析 ──────────────────────────────────────────────

def collect_docs():
    docs = []
    for root, dirs, files in os.walk(BASE):
        dirs[:] = sorted(
            (d for d in dirs if not d.startswith(".") and d not in EXCLUDE_DIRS),
            key=natural_key,
        )
        rel_root = os.path.relpath(root, BASE)
        rel_root = "" if rel_root == "." else rel_root.replace(os.sep, "/")
        for name in sorted(files, key=natural_key):
            if name.startswith(".") or not name.lower().endswith(".md"):
                continue
            docs.append(f"{rel_root}/{name}" if rel_root else name)
    docs.sort(key=natural_key)
    return docs


def collect_dirs(docs):
    dirs = {""}
    for rel in docs:
        acc = []
        for part in rel.split("/")[:-1]:
            acc.append(part)
            dirs.add("/".join(acc))
    return dirs


def parse_frontmatter(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm = {}
    key = None
    for raw in m.group(1).splitlines():
        stripped = raw.strip()
        if stripped.startswith("- ") and key:
            item = stripped[2:].strip().strip('"').strip("'")
            if item and isinstance(fm.get(key), list):
                fm[key].append(item)
            continue
        if ":" not in raw:
            continue
        k, v = raw.split(":", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        key = None
        if not v:
            key = k
            fm[k] = []
        elif v.startswith("[") and v.endswith("]"):
            fm[k] = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
        else:
            fm[k] = v
    return fm, text[m.end():]


def doc_title(body, rel):
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = H1_RE.match(line)
        if m:
            t = clean_title(m.group(1))
            if t:
                return t, True
    return strip_ext(posixpath.basename(rel)), False


def count_chars(body):
    return len(CJK_RE.findall(body)) + len(LATIN_RE.findall(body))


def make_excerpt(body, limit=170):
    text = re.sub(r"```.*?```", " ", body, flags=re.S)
    text = re.sub(r"~~~.*?~~~", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[\[([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]", lambda m: m.group(2) or m.group(1), text)
    text = re.sub(r"^\s*\|.*\|\s*$", " ", text, flags=re.M)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*>+\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", "", text, flags=re.M)
    text = re.sub(r"\*\*|__|~~", "", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def doc_meta(text, rel):
    fm, body = parse_frontmatter(text)
    title, has_h1 = doc_title(body, rel)
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    meta = {
        "t": title,
        "h1": has_h1,
        "tags": [t for t in tags if t][:6],
        "chars": count_chars(body),
        "x": make_excerpt(body),
    }
    for key, src in (("disc", "discipline"), ("cat", "category"), ("type", "type"), ("genre", "genre")):
        v = fm.get(src)
        if isinstance(v, str) and v:
            meta[key] = v
    return meta, body


# ── 链接解析 ────────────────────────────────────────────────

def resolve_ref(path, src_dir, doc_set, dir_set):
    p = path.strip()
    while p.startswith("./"):
        p = p[2:]
    if not p:
        return None
    p = posixpath.normpath(p)
    if p == ".":
        return "#/"
    cands = []
    if src_dir:
        c = posixpath.normpath(posixpath.join(src_dir, p))
        cands.append("" if c == "." else c)
    cands.append(p)
    for c in cands:
        if c in doc_set:
            return doc_route(c)
    for c in cands:
        if c == "":
            return "#/"
        if c in dir_set:
            return dir_route(c)
    if not posixpath.splitext(p)[1]:
        for c in cands:
            if c + ".md" in doc_set:
                return doc_route(c + ".md")
    return None


def slug_anchor(text):
    text = unquote(text).strip()
    return quote(cjk_slugify(text, "-"), safe="-")


def convert_wikilinks(text, rel, doc_set, dir_set):
    src_dir = posixpath.dirname(rel)

    def make(m):
        target = m.group(1).strip()
        alias = (m.group(2) or "").strip()
        anchor = ""
        if "#" in target:
            target, anchor = target.split("#", 1)
        target = target.strip()
        if not target:
            return m.group(0)
        site = resolve_ref(target, src_dir, doc_set, dir_set)
        if not site:
            return m.group(0)
        if anchor.strip():
            site += "#" + slug_anchor(anchor)
        return f"[{alias or target}]({site})"

    out = []
    in_fence = False
    for line in text.split("\n"):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        parts = line.split("`")
        for i in range(0, len(parts), 2):
            parts[i] = WIKI_RE.sub(make, parts[i])
        out.append("`".join(parts))
    return "\n".join(out)


def rewrite_links(rendered, rel, doc_set, dir_set):
    src_dir = posixpath.dirname(rel)

    def fix(m):
        attr, url, tail = m.group(1), m.group(2), m.group(3)
        if not url:
            return m.group(0)
        if url.startswith("#"):
            if url.startswith("#/"):
                return m.group(0)
            return f"{attr}#{slug_anchor(url[1:])}{tail}"
        if url.startswith(SKIP_HREF):
            return m.group(0)
        path, frag = url, ""
        if "#" in path:
            path, frag = path.split("#", 1)
            frag = "#" + slug_anchor(frag)
        if not path:
            return m.group(0)
        site = resolve_ref(unquote(path), src_dir, doc_set, dir_set)
        if not site:
            return m.group(0)
        return f"{attr}{site}{frag}{tail}"

    return HREF_RE.sub(fix, rendered)


# ── 渲染 ────────────────────────────────────────────────────

def render_markdown(body, rel, doc_set, dir_set, inject_h1=None):
    body = convert_wikilinks(body, rel, doc_set, dir_set)
    md = markdown.Markdown(
        extensions=[
            "fenced_code",
            "tables",
            "sane_lists",
            "nl2br",
            TocExtension(slugify=cjk_slugify, separator="-", toc_depth="2-3"),
        ]
    )
    rendered = md.convert(body)
    if inject_h1:
        rendered = f'<h1 id="{slug_anchor(inject_h1)}">{esc(inject_h1)}</h1>\n' + rendered
    return rewrite_links(rendered, rel, doc_set, dir_set)


# ── 页面骨架 ────────────────────────────────────────────────

def shell(home_html, doc_count, stamp):
    doc_count_text = fmt_int(doc_count)
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="light">
<meta name="theme-color" id="meta-theme-color" content="#fbf9f3">
<title>{esc(SITE_NAME)}</title>
<meta name="description" content="{esc(SITE_TAGLINE)}">
<link rel="stylesheet" href="/assets/reader.css?v={stamp}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>window.__GTM_URL__={json.dumps(GTM_URL)};window.__DOC_COUNT__={doc_count};window.__STAMP__={json.dumps(stamp)};</script>
{BOOT_JS}
</head>
<body class="home">
<a class="skip" href="#main">跳到正文</a>
<div class="progress" id="progress" aria-hidden="true"></div>
<header class="topbar">
  <button class="icon-btn" id="menu-btn" type="button" aria-label="打开目录" aria-expanded="false">☰</button>
  <a class="brand" href="#/"><span class="seal" aria-hidden="true">孤</span><span class="brand-text">孤独读者<span class="brand-sub">知识库</span></span></a>
  <div class="topbar-actions">
    <button class="search-btn" id="search-btn" type="button" aria-label="搜索全部文档"><span>搜索文档</span><kbd>⌘K</kbd></button>
    <button class="theme-toggle" data-theme-toggle type="button" aria-pressed="false" aria-label="切换到深色模式" title="切换到深色模式">
      <svg class="icon-moon" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
      <svg class="icon-sun" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32 1.41-1.41"/></svg>
    </button>
    <a class="gtm-link" href="{GTM_URL}" target="_blank" rel="noopener">GTM 总纲 ↗</a>
  </div>
</header>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="nav-filter"><input id="nav-filter" type="search" placeholder="筛选标题…" autocomplete="off" aria-label="筛选目录"></div>
    <nav id="nav-tree" class="nav-tree" aria-label="全部文档"><p class="nav-loading">载入目录…</p></nav>
    <div class="sidebar-foot">
      <a href="{GTM_URL}" target="_blank" rel="noopener">← 返回 GTM 总纲</a>
      <span class="foot-meta">全库 {doc_count_text} 篇文档</span>
    </div>
  </aside>
  <div class="scrim" id="scrim" hidden></div>
  <div class="content no-toc" id="content">
    <div id="view-home"><main class="main" id="main-home">
{home_html}
    </main></div>
    <div id="view-dir" hidden></div>
    <div id="view-page" hidden><main class="main" id="main">
      <nav class="crumbs" id="crumbs" aria-label="面包屑" hidden></nav>
      <div class="chips" id="chips" hidden></div>
      <article class="doc" id="doc"></article>
      <nav class="pager" id="pager" aria-label="上下篇" hidden></nav>
    </main></div>
    <aside class="toc" id="toc" hidden>
      <div class="toc-head">本页目录</div>
      <div class="toc-body" id="toc-body"></div>
    </aside>
  </div>
</div>
<div class="search-modal" id="search-modal" hidden>
  <div class="search-panel" role="dialog" aria-modal="true" aria-label="搜索文档">
    <div class="search-row">
      <input id="search-input" type="search" placeholder="搜索标题、标签、摘要关键词…" autocomplete="off" spellcheck="false" aria-label="搜索关键词">
      <kbd>Esc</kbd>
    </div>
    <div class="search-hint">↑ ↓ 选择 · Enter 打开 · 支持标题 / 标签 / 摘要匹配</div>
    <div class="search-results" id="search-results"></div>
  </div>
</div>
<script src="/assets/reader.js?v={stamp}" defer></script>
</body>
</html>
"""


def chips_html(meta):
    parts = []
    for label, key in (("学科", "disc"), ("方向", "cat"), ("类型", "type"), ("体裁", "genre")):
        v = meta.get(key)
        if v:
            parts.append(f'<span class="chip chip-key"><i>{label}</i>{esc(v)}</span>')
    for tag in meta.get("tags", []):
        parts.append(f'<span class="chip">{esc(tag)}</span>')
    chars = meta.get("chars") or 0
    if chars:
        minutes = max(1, round(chars / 450))
        parts.append(f'<span class="chip chip-dim">{fmt_chars(chars)} · 约 {minutes} 分钟</span>')
    if not parts:
        return ""
    return '<div class="chips">' + "".join(parts) + "</div>"


def doc_list_html(records):
    items = []
    for r in records:
        excerpt = esc(r["x"]) if r.get("x") else ""
        items.append(
            f'<li><a class="doc-link" href="{r["p"]}"><span class="doc-link-t">{esc(r["t"])}</span>'
            f'<span class="doc-link-x">{excerpt}</span></a></li>'
        )
    return '<ul class="doc-list">' + "".join(items) + "</ul>"


def page_home(stats, root_records):
    cards = []
    for top in stats["tops"]:
        name = esc(top["t"])
        count = fmt_int(top["n"])
        route = top["p"]
        sample = esc(top["x"])
        cards.append(
            f'<a class="mod-card" href="{route}">'
            f'<span class="mod-top"><span class="mod-name">{name}</span>'
            f'<span class="mod-count">{count} 篇</span></span>'
            f'<span class="mod-x">{sample}</span></a>'
        )
    stat_pairs = [
        ("文档", fmt_int(stats["dc"])),
        ("目录", fmt_int(stats["ic"])),
        ("字数", f"{stats['tc'] / 10000:.0f} 万"),
    ]
    stat_html = "".join(f'<div class="stat"><b>{v}</b><span>{k}</span></div>' for k, v in stat_pairs)
    doc_total = fmt_int(stats["dc"])
    root_list = doc_list_html(root_records) if root_records else ""
    return f"""<section class="home-hero">
  <p class="home-kicker">文学院课程体系 · 知识库</p>
  <h1 class="home-title">孤独读者<span class="home-thin">全库文档在线阅读</span></h1>
  <p class="home-sub">从先秦到当代，从中文到外文，从理论到创作——全部 {doc_total} 篇文档已在此预渲染成册，可直接按目录树或关键词检索阅读。</p>
  <div class="home-stats">{stat_html}</div>
  <div class="home-ctas">
    <button class="btn primary" id="home-search" type="button">搜索全部文档 <kbd>⌘K</kbd></button>
    <a class="btn ghost" href="{GTM_URL}" target="_blank" rel="noopener">GTM 总纲 ↗</a>
  </div>
</section>
<section class="home-sec">
  <h2 class="sec-h2">知识库总目</h2>
  <div class="mod-grid">{"".join(cards)}</div>
</section>
{f'<section class="home-sec"><h2 class="sec-h2">总览文档</h2>{root_list}</section>' if root_list else ""}
"""


# ── 构建 ────────────────────────────────────────────────────

def count_under(node):
    total = len(node["d"])
    for child in node["c"]:
        total += count_under(child)
    node["n"] = total
    return total


def sample_titles(node, k=3):
    out = [d["t"] for d in node["d"][:k]]
    for child in node["c"]:
        if len(out) >= k:
            break
        out.extend(sample_titles(child, k - len(out)))
    return out[:k]


def main():
    ap = argparse.ArgumentParser(description="孤独读者知识库阅读站构建（打包 SPA）")
    ap.add_argument("--clean", action="store_true", help="兼容旧参数；本版本始终全量重建")
    ap.parse_args()

    t0 = time.time()
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    docs = collect_docs()
    dir_set = collect_dirs(docs)
    doc_set = set(docs)
    doc_count = len(docs)

    # 全文渲染
    payloads = []
    total_chars = 0
    for rel in docs:
        with open(os.path.join(BASE, rel), encoding="utf-8", errors="replace") as f:
            text = f.read()
        meta, body = doc_meta(text, rel)
        content = render_markdown(
            body, rel, doc_set, dir_set,
            inject_h1=None if meta["h1"] else meta["t"],
        )
        total_chars += meta.get("chars", 0)
        payloads.append((rel, {"t": meta["t"], "h": content, "c": chips_html(meta)}, meta))

    # 正文分块
    chunks = []
    chunk_ends = []
    cur = {}
    size = 0
    count = 0
    for rel, payload, _meta in payloads:
        cur[rel] = payload
        count += 1
        size += len((payload["h"] + payload["c"] + rel).encode("utf-8")) + 64
        if size >= CHUNK_BYTES:
            chunks.append(cur)
            chunk_ends.append(count)
            cur = {}
            size = 0
    if cur:
        chunks.append(cur)
        chunk_ends.append(count)

    # 目录树
    root = {"t": "全部文档", "p": "#/", "c": [], "d": []}
    dir_nodes = {"": root}
    for rel, _payload, meta in payloads:
        parts = rel.split("/")
        parent = ""
        for i in range(len(parts) - 1):
            cur_path = "/".join(parts[: i + 1])
            node = dir_nodes.get(cur_path)
            if node is None:
                node = {"t": parts[i], "p": dir_route(cur_path), "c": [], "d": []}
                dir_nodes[cur_path] = node
                dir_nodes[parent]["c"].append(node)
            parent = cur_path
        dir_nodes[parent]["d"].append({"t": meta["t"], "r": rel, "p": doc_route(rel)})
    for node in dir_nodes.values():
        node["c"].sort(key=lambda n: natural_key(n["t"]))
    count_under(root)
    dir_count = max(0, len(dir_nodes) - 1)

    tops = [
        {"t": child["t"], "p": child["p"], "n": child["n"], "x": "、".join(sample_titles(child))}
        for child in root["c"]
    ]
    root_records = [
        {"t": meta["t"], "p": doc_route(rel), "x": meta.get("x", "")}
        for rel, _payload, meta in payloads
        if "/" not in rel
    ]
    stats = {"dc": doc_count, "ic": dir_count, "tc": total_chars, "tops": tops}

    nav = {
        "t": root["t"], "p": root["p"], "c": root["c"], "d": root["d"], "n": root["n"],
        "f": docs, "cs": chunk_ends, "s": {"dc": doc_count, "ic": dir_count, "tc": total_chars},
    }
    search = []
    for rel, payload, meta in payloads:
        group = " ".join(
            x for x in (
                list(meta.get("tags", []))
                + [meta.get(k, "") for k in ("disc", "cat", "type", "genre")]
            ) if x
        )
        search.append({"u": doc_route(rel), "t": payload["t"], "g": group, "x": meta.get("x", "")})

    stamp = str(int(time.time()))
    write_file(os.path.join(DIST, "index.html"), shell(page_home(stats, root_records), doc_count, stamp))
    write_file(os.path.join(DIST, "assets", "nav.json"), jdump(nav))
    write_file(os.path.join(DIST, "assets", "search.json"), jdump(search))
    for i, chunk in enumerate(chunks):
        write_file(os.path.join(DIST, "assets", f"c-{i}.json"), jdump(chunk))
    write_file(os.path.join(DIST, "favicon.svg"), FAVICON)
    for name in ("reader.css", "reader.js"):
        shutil.copy2(os.path.join(ASSETS_SRC, name), os.path.join(DIST, "assets", name))

    files = 0
    total_bytes = 0
    for dirpath, _dirs, names in os.walk(DIST):
        for name in names:
            files += 1
            total_bytes += os.path.getsize(os.path.join(dirpath, name))

    elapsed = time.time() - t0
    print(f"文档 {fmt_int(doc_count)} 篇 · 目录 {fmt_int(dir_count)} 个 · 分块 {len(chunks)} 块")
    print(f"字数 {total_chars / 10000:.0f} 万 · 产物 {total_bytes / 1048576:.1f} MB / {files} 个文件")
    print(f"耗时 {elapsed:.1f}s · 输出 {DIST}")


if __name__ == "__main__":
    main()
