#!/usr/bin/env python3
"""Render all six books into one standalone browser-test HTML file."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

import markdown
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "book"
AUDITS = BOOK / "audits"
CODES = [("bob", "身体之书"), ("boc", "创造之书"), ("bol", "孤独之书"), ("bom", "意义之书"), ("bos", "力量之书"), ("bot", "时间之书")]
CHAPTER_LINK = re.compile(r"^(?:\.\./)?(?:(bob|boc|bol|bom|bos|bot)/)?(Ch(\d{2})_[^)#]+\.md)(?:#.*)?$")


def convert_links(soup: BeautifulSoup, current_code: str) -> None:
    for link in soup.find_all("a", href=True):
        href = link["href"]
        match = CHAPTER_LINK.match(href)
        if match:
            target_code = match.group(1) or current_code
            link["href"] = f"#chapter-{target_code}-{match.group(3)}"
        elif href.startswith(("http://", "https://", "mailto:")):
            link["target"] = "_blank"
            link["rel"] = "noopener noreferrer"


def main() -> None:
    coverage = json.loads((AUDITS / "coverage.json").read_text(encoding="utf-8"))
    snapshot = coverage["summary"]["snapshot_sha256"]
    converter = markdown.Markdown(extensions=["extra", "tables", "sane_lists", "toc"], output_format="html5")
    nav_by_book = []
    articles = []
    for code, name in CODES:
        links = []
        for path in sorted((BOOK / code).glob("Ch*.md")):
            match = re.match(r"Ch(\d{2})_", path.name)
            if not match:
                continue
            number = int(match.group(1))
            source = path.read_text(encoding="utf-8")
            body = source.split("---", 2)[-1] if source.startswith("---\n") else source
            converter.reset()
            fragment = BeautifulSoup(converter.convert(body), "html.parser")
            convert_links(fragment, code)
            for table_index, table in enumerate(fragment.find_all("table"), 1):
                for header_cell in table.find_all("th"):
                    header_cell["scope"] = "col"
                caption = table.find("caption")
                label = caption.get_text(" ", strip=True) if caption else f"{name}第{number}章表格{table_index}"
                wrapper = soup_wrapper = fragment.new_tag("div", attrs={
                    "class": "table-wrap", "tabindex": "0", "role": "region",
                    "aria-label": f"可横向滚动表格：{label}",
                })
                table.wrap(wrapper)
            for image in fragment.find_all("img"):
                image.setdefault("alt", "")
            article_id = f"chapter-{code}-{number:02d}"
            title_match = re.search(r"^title:\s*[\"']?(.+?)[\"']?\s*$", source, re.MULTILINE)
            title = title_match.group(1) if title_match else path.stem
            links.append(f'<a href="#{article_id}" data-book="{code}" data-chapter="{number:02d}">{number:02d} · {html.escape(title)}</a>')
            articles.append(f'<article id="{article_id}" data-book="{code}" data-chapter="{number:02d}" hidden>{fragment.decode()}</article>')
        nav_by_book.append(f'<section class="book-nav"><h2>{html.escape(name)}</h2><div class="chapter-links">{"".join(links)}</div></section>')
    options = "".join(f'<option value="{code}">{html.escape(name)}</option>' for code, name in CODES)
    page = f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>六书浏览器渲染与可访问性测试</title>
<style>
:root {{ color-scheme: light; --bg:#fff; --fg:#17202a; --muted:#465362; --line:#aeb8c2; --accent:#174ea6; --focus:#b3261e; }}
* {{ box-sizing:border-box; }}
html {{ font-size:100%; scroll-behavior:smooth; }}
body {{ margin:0; background:var(--bg); color:var(--fg); font-family:system-ui,-apple-system,"Segoe UI","Noto Sans CJK SC",sans-serif; line-height:1.75; }}
a {{ color:var(--accent); text-underline-offset:.18em; }}
a:focus-visible, button:focus-visible, select:focus-visible, .table-wrap:focus-visible {{ outline:3px solid var(--focus); outline-offset:3px; }}
.skip-link {{ position:absolute; left:1rem; top:-5rem; padding:.75rem 1rem; background:var(--fg); color:var(--bg); z-index:10; }}
.skip-link:focus {{ top:1rem; }}
header {{ border-bottom:1px solid var(--line); padding:1rem clamp(1rem,4vw,3rem); }}
header h1 {{ margin:.2rem 0; font-size:clamp(1.4rem,3vw,2rem); }}
header p {{ margin:.3rem 0; color:var(--muted); }}
.layout {{ display:grid; grid-template-columns:minmax(15rem,20rem) minmax(0,1fr); gap:2rem; max-width:90rem; margin:auto; padding:1.5rem clamp(1rem,4vw,3rem); }}
nav {{ border-right:1px solid var(--line); padding-right:1rem; }}
nav label {{ display:block; font-weight:700; margin-bottom:.4rem; }}
select {{ width:100%; min-height:44px; font:inherit; padding:.4rem; }}
.chapter-links {{ display:grid; gap:.25rem; margin:.5rem 0 1.2rem; }}
.chapter-links a {{ display:block; min-height:44px; padding:.45rem .55rem; border-radius:.25rem; text-decoration:none; }}
.chapter-links a:hover, .chapter-links a[aria-current="true"] {{ background:#e8f0fe; }}
main {{ min-width:0; }}
article {{ max-width:72rem; }}
article h1 {{ font-size:clamp(1.6rem,4vw,2.4rem); line-height:1.25; }}
article h2 {{ margin-top:2.2rem; border-bottom:1px solid var(--line); padding-bottom:.3rem; }}
article h3 {{ margin-top:1.6rem; }}
article p, article li, article td, article th {{ overflow-wrap:anywhere; }}
.table-wrap {{ max-width:100%; overflow-x:auto; margin:1rem 0; padding:.25rem; border:1px solid var(--line); border-radius:.25rem; }}
table {{ border-collapse:collapse; width:100%; min-width:32rem; }}
th, td {{ border:1px solid var(--line); padding:.55rem .65rem; vertical-align:top; text-align:left; }}
th {{ background:#f3f6fa; }}
pre {{ max-width:100%; overflow-x:auto; padding:1rem; background:#f3f6fa; border:1px solid var(--line); }}
code {{ font-family:ui-monospace,SFMono-Regular,Consolas,monospace; }}
.mobile-test {{ width:375px !important; max-width:375px !important; margin:0 !important; padding:1rem !important; }}
.text-test {{ font-size:200% !important; }}
.sr-status {{ position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); }}
@media (max-width:800px) {{ .layout {{ grid-template-columns:1fr; }} nav {{ border-right:0; border-bottom:1px solid var(--line); padding-right:0; }} }}
</style>
</head>
<body>
<a class="skip-link" href="#main">跳到正文</a>
<header><h1>六书浏览器渲染与可访问性测试</h1><p>快照 <code>{snapshot}</code> · 138 章 · 仅用于布局、键盘与语义结构验证</p></header>
<div class="layout" id="app">
<nav aria-label="章节导航"><label for="book-select">选择书籍</label><select id="book-select">{options}</select><div id="book-links"></div></nav>
<main id="main" tabindex="-1"><p class="sr-status" id="status" aria-live="polite"></p>{"".join(articles)}</main>
</div>
<script>
const navData = {json.dumps({code: "".join(links) for code, links in zip([c for c,_ in CODES], [])})};
const linksByBook = {{}};
for (const section of document.querySelectorAll('.book-nav')) {{}}
const select = document.getElementById('book-select');
for (const wrapper of document.querySelectorAll('.table-wrap')) {{
  wrapper.addEventListener('keydown', event => {{
    const amount = Math.max(80, wrapper.clientWidth * 0.25);
    if (event.key === 'ArrowRight') wrapper.scrollLeft += amount;
    else if (event.key === 'ArrowLeft') wrapper.scrollLeft -= amount;
    else if (event.key === 'Home') wrapper.scrollLeft = 0;
    else if (event.key === 'End') wrapper.scrollLeft = wrapper.scrollWidth;
    else return;
    event.preventDefault();
  }});
}}
const linksHost = document.getElementById('book-links');
const template = document.createElement('template');
template.innerHTML = {json.dumps("".join(nav_by_book))};
const sections = template.content.querySelectorAll('.book-nav');
const names = {json.dumps({code: name for code, name in CODES})};
function show(id) {{
  let article = document.getElementById(id);
  if (!article) article = document.getElementById('chapter-bob-06');
  for (const item of document.querySelectorAll('article')) item.hidden = item !== article;
  for (const link of document.querySelectorAll('.chapter-links a')) link.setAttribute('aria-current', link.getAttribute('href') === '#' + article.id ? 'true' : 'false');
  document.getElementById('status').textContent = `已进入${{names[article.dataset.book]}}第${{Number(article.dataset.chapter)}}章`;
  select.value = article.dataset.book;
  renderLinks(article.dataset.book);
  window.scrollTo(0,0);
}}
function renderLinks(code) {{
  linksHost.replaceChildren();
  const index = Object.keys(names).indexOf(code);
  linksHost.append(sections[index].cloneNode(true));
}}
select.addEventListener('change', () => show(`chapter-${{select.value}}-01`));
window.addEventListener('hashchange', () => show(location.hash.slice(1)));
show(location.hash.slice(1) || 'chapter-bob-06');
window.bookTest = {{ show, names }};
</script>
</body>
</html>'''
    output = AUDITS / "rendered_six_books.html"
    output.write_text(page, encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
