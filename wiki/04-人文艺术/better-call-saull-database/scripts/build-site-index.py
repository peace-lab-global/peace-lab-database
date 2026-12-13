#!/usr/bin/env python3
"""
生成站点导航与搜索索引。

产出三个文件（均需提交入库，Pages 直接消费）：
    docs/_sidebar.md   完整可折叠侧边栏树，覆盖全部 Markdown 文档
    docs/_search.json  预建搜索索引（标题 + 目录 + 元数据 + 摘要 + 倒排表）
    docs/_coverpage.md 仅重写标记之间的专题清单区块，其余正文保留手工内容

用法：
    python3 scripts/build-site-index.py            # 生成
    python3 scripts/build-site-index.py --check    # 仅校验是否最新（CI 用，不写文件）
    python3 scripts/build-site-index.py --stats    # 只打印覆盖统计

为什么搜索索引要预建：
    docsify 自带搜索是「按下第一个字符时把 search.paths 里的每个文档抓进浏览器建索引」。
    本库 997 个文档共 17.9 MB，全量即首屏卡死；且其分词按非字母字符切分，中文整句成一个
    token，实测「森林」只命中 1 条。预建索引改为一次请求 + CJK 二元组分词。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law_metadata import parse_frontmatter_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# 与 scripts/check-links.py 保持一致的非内容目录
SKIP_DIRS = {
    ".git", ".claude", ".crush", ".codex", ".qoder", ".cleanup-backup",
    "node_modules", ".github", "scripts", "exports", "reports", "docs", "venv",
}

# 侧边栏顶层模块的展示名与顺序（未列出的目录按名称追加在后）
MODULE_LABELS = [
    ("laws", "法律法规"),
    ("law-cases", "法律案例"),
    ("forensic-medicine", "法医鉴定学"),
    ("criminal-investigation", "刑事侦查"),
    ("labor-law", "劳动法"),
    ("elder-law", "老年法"),
    ("divorce-affairs", "离婚与婚外情"),
    ("sex-crimes", "性犯罪治理"),
    ("prostitution", "涉黄犯罪"),
    ("gambling", "涉赌犯罪"),
    ("drugs", "涉毒犯罪"),
    ("telecom-fraud", "电信诈骗"),
    ("information-security", "信息安全"),
    ("cross-border-compliance", "跨境合规"),
    ("legal-media", "法律自媒体"),
    ("cemeteries", "墓地信息库"),
]

ROOT_DOCS = ["README.md", "INDEX.md", "用户手册.md", "CONTRIBUTING.md", "EVALUATION.md"]

# LICENSE 没有 .md 后缀，docsify 取不到正文（会拼成 LICENSE.md 再 404），
# 所以侧边栏里直接指向仓库页而不是本地文件。
REPO_URL = "https://github.com/better-call-saull/better-call-saull-database"
EXTRA_ROOT_LINKS = [("许可证", f"{REPO_URL}/blob/main/LICENSE")]

MODULE_LABELS_DICT = dict(MODULE_LABELS)

# 封面 docs/_coverpage.md 的专题清单生成区。封面原先手工列了 7 个专题（实际 20 个）
# 且全是不带链接的纯文本，与内容早就脱节；这里把清单交回生成器，和侧边栏同源。
COVER_START = "<!-- cover:modules:start -->"
COVER_END = "<!-- cover:modules:end -->"

LATIN_TOKEN_RE = re.compile(r"[a-zA-Z0-9_§]{2,}")
CJK_RE = re.compile(r"[㐀-䶿一-鿿]")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.*)$")
# 目录前缀编号（01-xxx / 02_xxx）仅用于排序，展示时去掉
ORDER_PREFIX_RE = re.compile(r"^(\d+)[-_．.\s]+(.*)$")
CODE_FENCE_RE = re.compile(r"^(```|~~~)")
# 列表项要摘掉标记再入摘要，正文本身是有用的；但 `**(1)** Subject to…` 这类
# 加粗开头的法条行不是列表项，不能按首字符是 * 就整行丢掉
BULLET_RE = re.compile(r"^[-*+]\s+")
HR_RE = re.compile(r"^(?:[-*_]\s*){3,}$")


def is_cjk(ch: str) -> bool:
    return "\u3400" <= ch <= "\u4dbf" or "\u4e00" <= ch <= "\u9fff"


def iter_docs():
    """遍历仓库内容文档，返回仓库根相对路径（POSIX 风格）。"""
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        parts = rel.split("/")
        if any(p in SKIP_DIRS or p.startswith(".") for p in parts[:-1]):
            continue
        yield rel


def read_text(rel: str) -> str:
    try:
        return (ROOT / rel).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return (ROOT / rel).read_text(encoding="utf-8", errors="ignore")


def split_frontmatter(text: str):
    """返回 (frontmatter dict 或 None, 去掉 frontmatter 的正文)。"""
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    raw = text[3:end]
    body = text[end + 4:] if len(text) > end + 4 else ""
    try:
        fm = parse_frontmatter_text(text)
    except Exception:
        fm = None
    return (fm or None), body


def first_heading(body: str) -> str:
    for line in body.splitlines():
        if line.startswith("#"):
            return line.lstrip("#").strip()
    return ""


SNIPPET_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
SNIPPET_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
SNIPPET_BOLD_RE = re.compile(r"\*\*|\*")
SNIPPET_CODE_RE = re.compile(r"`+")
SNIPPET_TAG_RE = re.compile(r"</?[a-zA-Z][^>]*>")


def flatten_inline(text: str) -> str:
    """摘要里去掉 Markdown 记号，只留读得懂的话。

    搜索面板把 snippet 当纯文本转义输出，`**风险**`、`[标题](url)` 会带着星号和
    括号原样显示。星号只剥成对/单个 emphasis 记号；下划线不动——协议模板里的
    `________（姓名）` 是填空，不是 emphasis。
    """
    text = SNIPPET_IMAGE_RE.sub("", text)
    text = SNIPPET_LINK_RE.sub(r"\1", text)
    text = SNIPPET_TAG_RE.sub("", text)
    text = SNIPPET_CODE_RE.sub("", text)
    text = SNIPPET_BOLD_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def sort_key(name: str):
    m = ORDER_PREFIX_RE.match(name)
    if m:
        return (0, int(m.group(1)), name)
    return (1, 0, name)


def display_dir(name: str) -> str:
    m = ORDER_PREFIX_RE.match(name)
    return m.group(2) if m else name


def encode_link(rel: str) -> str:
    """Markdown 链接目标：空格必须转义，否则 marked 在第一个空格处截断。

    % 必须最先替换，否则后面 %20 之类引入的 % 会被二次转义成 %2520。
    """
    out = rel
    for ch, esc in (("%", "%25"), (" ", "%20"), ("#", "%23"), ("?", "%3F")):
        out = out.replace(ch, esc)
    return out


def collect_docs():
    """读取全部文档的标题、模块、目录结构与摘要。"""
    docs = []
    for rel in iter_docs():
        text = read_text(rel)
        fm, body = split_frontmatter(text)
        fm = fm or {}

        title = ""
        for key in ("LinkTitle", "title", "case_name", "name"):
            v = fm.get(key)
            if isinstance(v, str) and v.strip():
                title = v.strip()
                break
        if not title:
            title = first_heading(body)
        if not title:
            title = Path(rel).stem

        headings = []
        in_fence = False
        for line in body.splitlines():
            if CODE_FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = HEADING_RE.match(line)
            if m and len(m.group(1)) >= 2:
                h = m.group(2).strip().rstrip("#").strip()
                if h and h not in headings:
                    headings.append(h)

        prose = []
        cells = []
        in_fence = False
        for line in body.splitlines():
            s = line.strip()
            if not s:
                continue
            if CODE_FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence or s.startswith("#") or s.startswith("!"):
                continue
            if HR_RE.match(s):
                continue
            if s.startswith(">"):
                # 引用块多为"完整正文已抓取""待补充"一类批注，不是文档在讲什么
                continue
            if s.startswith("|"):
                # 表格行不进正文摘要，但留作兜底：法条类骨架条目通篇是表格，
                # 完全丢掉摘要就是空白，用户只看到一个标题
                if set(s) - set("|-: "):
                    cells.extend(c.strip() for c in s.strip("|").split("|") if c.strip())
                continue
            prose.append(BULLET_RE.sub("", s, count=1))
            if sum(len(p) for p in prose) > 400:
                break
        snippet = flatten_inline(" ".join(prose))[:180]
        if not snippet and cells:
            snippet = flatten_inline(" · ".join(cells))[:180]
        if not snippet and headings:
            snippet = " · ".join(headings[:4])

        parts = rel.split("/")
        module = parts[0] if len(parts) > 1 else ""
        docs.append({
            "path": rel,
            "title": title,
            "module": module,
            "headings": headings[:12],
            "snippet": snippet,
            "categories": [c for c in (fm.get("categories") or []) if isinstance(c, str)][:1],
            "search_text": "\n".join([title, " ".join(headings), body[:SEARCH_BODY_CHARS]]).lower(),
        })
    return docs


# ---------------------------------------------------------------- 侧边栏生成

def build_tree(docs):
    """rel path -> 目录树。node = {"files": [...], "dirs": {name: node}}"""
    def new():
        return {"files": [], "dirs": {}}

    tree = new()
    for d in docs:
        parts = d["path"].split("/")
        node = tree
        for p in parts[:-1]:
            node = node["dirs"].setdefault(p, new())
        node["files"].append(d)
    return tree


def facet_groups(files):
    """文件数很多时按 frontmatter categories 拆分；命中率不足 60% 则不拆。"""
    if len(files) <= 60:
        return None
    hit = defaultdict(list)
    for f in files:
        cat = f["categories"][0] if f.get("categories") else ""
        hit[cat or "未分类"].append(f)
    if sum(len(v) for k, v in hit.items() if k != "未分类") < len(files) * 0.6:
        return None
    return hit


def label_of(doc) -> str:
    t = doc["title"].replace("[", "［").replace("]", "］").replace("|", "／")
    return t[:60]


def render_dir(name, node, depth, lines, is_module_root=False):
    pad = "  " * depth
    entries = sorted(node["dirs"].keys(), key=sort_key)
    files = sorted(node["files"], key=lambda d: sort_key(Path(d["path"]).stem))

    if name and not is_module_root:
        shown = display_dir(name)
        count = count_docs(node)
        lines.append(f"{pad}* {shown}（{count}）")
        depth += 1
        pad = "  " * depth

    readme = next((f for f in files if Path(f["path"]).name == "README.md"), None)
    if readme:
        lines.append(f"{pad}* [📑 本页目录]({encode_link(readme['path'])})")
    for f in files:
        if f is readme:
            continue
        lines.append(f"{pad}* [{label_of(f)}]({encode_link(f['path'])})")

    for sub in entries:
        render_dir(sub, node["dirs"][sub], depth, lines)


def count_docs(node):
    n = len(node["files"])
    for sub in node["dirs"].values():
        n += count_docs(sub)
    return n


def build_sidebar(docs):
    tree = build_tree(docs)
    modules = []
    lines = [
        # 侧边栏本来就是链接清单，没有 H1；用文件级指令放行，避免把 MD041 全局关掉
        "<!-- markdownlint-disable-file MD041 -->",
        "<!-- 本文件由 scripts/build-site-index.py 自动生成，请勿手工编辑。 -->",
        "<!-- 重新生成：make site-index -->",
        "",
    ]

    known = {m for m, _ in MODULE_LABELS}
    label_by_module = dict(MODULE_LABELS)

    root_files = [d for d in docs if "/" not in d["path"]]
    by_path = {d["path"]: d for d in root_files}
    ordered_root = [by_path[p] for p in ROOT_DOCS if p in by_path]
    ordered_root += [d for d in root_files if d not in ordered_root]

    for d in ordered_root:
        name = Path(d["path"]).name
        if name == "README.md":
            lines.append(f"* [🏠 首页]({encode_link(name)})")
        else:
            lines.append(f"* [{d['title']}]({encode_link(name)})")
    for label, url in EXTRA_ROOT_LINKS:
        lines.append(f"* [{label}]({url})")
    lines.append("")
    lines.append("---")
    lines.append("")

    def emit_module(module, label):
        node = tree["dirs"].get(module)
        if not node:
            return
        total = count_docs(node)
        lines.append(f"* {label}（{total}）")
        entries = sorted(node["dirs"].keys(), key=sort_key)
        files = sorted(node["files"], key=lambda d: sort_key(Path(d["path"]).stem))
        readme = next((f for f in files if Path(f["path"]).name == "README.md"), None)
        if readme:
            lines.append(f"  * [📑 {label}总览]({encode_link(readme['path'])})")
        modules.append((label, total, readme["path"] if readme else ""))

        # 模块根下的散落文件：能按分类拆就拆，否则直接列
        loose = [f for f in files if f is not readme]
        groups = facet_groups(loose)
        if groups:
            for cat in sorted(groups, key=sort_key):
                lines.append(f"  * {cat}（{len(groups[cat])}）")
                for f in sorted(groups[cat], key=lambda d: label_of(d)):
                    lines.append(f"    * [{label_of(f)}]({encode_link(f['path'])})")
        else:
            for f in loose:
                lines.append(f"  * [{label_of(f)}]({encode_link(f['path'])})")

        for sub in entries:
            render_dir(sub, node["dirs"][sub], 1, lines)
        lines.append("")

    for module, label in MODULE_LABELS:
        emit_module(module, label)
    for module in sorted(set(tree["dirs"]) - known - {""}):
        emit_module(module, display_dir(module))

    return "\n".join(lines).rstrip() + "\n", modules


def build_cover_modules(modules):
    """封面专题清单：每个模块一行链接 + 篇数。

    没有 README 的模块退化为纯文本 —— 宁可少一个入口，也不能给出点不开的死链。
    """
    lines = []
    for label, total, readme in modules:
        if readme:
            lines.append(f"- [{label}（{total}）]({encode_link(readme)})")
        else:
            lines.append(f"- {label}（{total}）")
    return "\n".join(lines)


def splice_cover(original, block):
    """把 block 写进 docs/_coverpage.md 的标记区间，区间之外原样保留。"""
    start = original.find(COVER_START)
    end = original.find(COVER_END)
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"封面缺少生成区标记 {COVER_START} / {COVER_END}")
    head = original[:start + len(COVER_START)]
    tail = original[end:]
    return head + "\n\n" + block + "\n\n" + tail


# ---------------------------------------------------------------- 搜索索引

MAX_DF_RATIO = 0.25               # 单条 term 最多命中 25% 文档，否则无区分度
# 每篇正文进索引的字符上限。定这个数不是拍的：实测 2000 字只能完整覆盖 31% 的文档，
# 后果是法条类长文（IRC 15697 行）里 withholding、taxable 这类核心词根本搜不到——
# 检索型知识库最不该出的错。放到 20000 字覆盖到 93.5%，索引从 3.3MB 涨到约 6.8MB
# （gzip 后 2.2MB），且只在用户第一次敲搜索框时才拉，之后走浏览器缓存。
SEARCH_BODY_CHARS = 20_000
# 整个 _search.json 的字节上限（不是倒排表的上限：浏览器下载的是整个文件，
# 上限只有对齐到"用户实际拉到的东西"才有意义）。当前 6.8MB，留 1.2MB 余量给
# 后续入库的文档。触顶时按 df 升序砍掉最生僻的词条并告警，让作者知道自己拿
# 检索覆盖换了体积，而不是让索引在无声中缩水。
SEARCH_BUDGET_BYTES = 8_000_000


def tokenize(text):
    terms = set(t for t in LATIN_TOKEN_RE.findall(text))
    runs = []
    cur = []
    for c in text:
        if is_cjk(c):
            cur.append(c)
        else:
            if cur:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)
    for run in runs:
        if len(run) == 1:
            terms.add(run[0])
            continue
        for i in range(len(run) - 1):
            terms.add(run[i] + run[i + 1])
        for ch in run:
            terms.add("#" + ch)          # 单字查询回退：'#法' -> 含该字文档
    return terms


def build_search(docs):
    index = defaultdict(set)
    for i, d in enumerate(docs):
        for t in tokenize(d["search_text"]):
            index[t].add(i)

    n = len(docs)
    max_df = max(3, int(n * MAX_DF_RATIO))
    terms = {t: sorted(ids) for t, ids in index.items() if len(ids) <= max_df}

    # tokenize 用 set 去重，键序随进程哈希种子变化；不排序的话同一份内容每次
    # 生成的字节都不同，--check 会永远判定"索引已过期"
    terms = {t: terms[t] for t in sorted(terms)}

    meta = [
        {"p": d["path"], "t": d["title"], "m": d["module"],
         "l": MODULE_LABELS_DICT.get(d["module"], display_dir(d["module"])),
         "h": d["headings"][:6], "s": d["snippet"]}
        for d in docs
    ]
    blob = {"v": "", "cap": SEARCH_BODY_CHARS, "docs": meta, "terms": terms}
    digest = hashlib.sha1(json.dumps(meta, ensure_ascii=False).encode()).hexdigest()[:12]
    blob["v"] = digest
    if index_size(blob) <= SEARCH_BUDGET_BYTES:
        return blob

    # 触顶就按真实字节砍：df 越大越泛（"的"、"article" 这类几乎人人命中），先丢的就是它。
    # 逐条估字节不行——中文字符 UTF-8 占 3 字节、序号过 999 占 4 字符，估算比真值小一成，
    # 会白砍一批词条却没换来预算达标。体积随保留条数单调，所以二分而不是按固定比例轮砍，
    # 后者会一次砍掉 10% 词条、远比预算需要的多。
    ranked = sorted(terms.items(), key=lambda kv: (len(kv[1]), kv[0]))
    lo, hi = 0, len(ranked)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        probe = _with_terms(blob, ranked[:mid])
        if index_size(probe) <= SEARCH_BUDGET_BYTES:
            lo = mid
        else:
            hi = mid - 1
    dropped = len(ranked) - lo
    blob = _with_terms(blob, ranked[:lo])
    print(f"  ! 搜索索引超出 {SEARCH_BUDGET_BYTES // 1000000}MB 预算，"
          f"已舍弃 {dropped} 个高频词条：检索覆盖下降，需要决定是放宽预算还是压低"
          f" SEARCH_BODY_CHARS")
    return blob


def _with_terms(blob, pairs):
    """替换 terms 并复制 blob，键序固定为字典序，保证同一份内容输出同样的字节。"""
    kept = dict(pairs)
    out = dict(blob)
    out["terms"] = {t: kept[t] for t in sorted(kept)}
    return out


def index_size(blob):
    return len(json.dumps(blob, ensure_ascii=False, separators=(",", ":")).encode())


# ---------------------------------------------------------------- 入口

def generate(docs):
    sidebar, modules = build_sidebar(docs)
    search = build_search(docs)
    search_text = json.dumps(search, ensure_ascii=False, separators=(",", ":"))
    return sidebar, search_text, build_cover_modules(modules)


def main():
    parser = argparse.ArgumentParser(description="生成站点侧边栏树与搜索索引")
    parser.add_argument("--check", action="store_true", help="只校验产物是否最新")
    parser.add_argument("--stats", action="store_true", help="只打印统计")
    args = parser.parse_args()

    docs = collect_docs()
    sidebar, search_text, cover_modules = generate(docs)

    sidebar_path = ROOT / "docs" / "_sidebar.md"
    search_path = ROOT / "docs" / "_search.json"
    cover_path = ROOT / "docs" / "_coverpage.md"
    raw = search_text.encode()
    gz = len(__import__("gzip").compress(raw))

    linked = set(re.findall(r"\]\(([^)]+)\)", sidebar))
    unlinked = [d["path"] for d in docs if encode_link(d["path"]) not in linked]
    search_obj = json.loads(search_text)
    n_terms = len(search_obj["terms"])
    n_postings = sum(len(v) for v in search_obj["terms"].values())

    cover_old = cover_path.read_text(encoding="utf-8") if cover_path.exists() else None
    cover_error = ""
    cover_new = cover_old
    if cover_old is None:
        cover_error = "缺少 docs/_coverpage.md"
    else:
        try:
            cover_new = splice_cover(cover_old, cover_modules)
        except ValueError as exc:
            cover_error = str(exc)

    print(f"文档总数: {len(docs)}")
    print(f"侧边栏收录: {len(linked)} 条链接, {len(sidebar) // 1024} KB")
    print(f"未被侧边栏收录: {len(unlinked)}")
    print(f"封面专题清单: {len(cover_modules.splitlines())} 个模块")
    print(f"搜索索引: {len(raw) // 1024} KB (gzip {gz // 1024} KB), 词条 {n_terms}, 倒排 {n_postings}")

    if args.stats:
        for p in unlinked[:20]:
            print(f"  未收录: {p}")
        return 0

    if args.check:
        stale = []
        if not sidebar_path.exists() or sidebar_path.read_text(encoding="utf-8") != sidebar:
            stale.append("docs/_sidebar.md")
        if not search_path.exists() or search_path.read_bytes() != raw:
            stale.append("docs/_search.json")
        if cover_error:
            stale.append(f"docs/_coverpage.md：{cover_error}")
        elif cover_new != cover_old:
            stale.append("docs/_coverpage.md")
        if unlinked:
            stale.append(f"{len(unlinked)} 个文档未进入导航")
        if stale:
            print("\n索引已过期或缺失：")
            for s in stale:
                print(f"  - {s}")
            print("请运行: make site-index")
            return 1
        print("索引为最新")
        return 0

    if cover_error:
        print(f"\n拒绝写入：{cover_error}")
        return 1

    if unlinked:
        print("警告：以下文档未进入导航（通常为根文档被去重），请检查：")
        for p in unlinked[:10]:
            print(f"  - {p}")

    sidebar_path.write_text(sidebar, encoding="utf-8")
    search_path.write_bytes(raw)
    cover_path.write_text(cover_new, encoding="utf-8")
    print(f"\n已写入 {sidebar_path.relative_to(ROOT)}、{search_path.relative_to(ROOT)}"
          f" 与 {cover_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
