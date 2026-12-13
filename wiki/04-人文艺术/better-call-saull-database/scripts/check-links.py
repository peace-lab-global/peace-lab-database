#!/usr/bin/env python3
"""
检查知识库内部 Markdown 链接有效性。

链接按 docsify（而非纯文件系统）的规则判定，因为本仓库的读者入口是 docs/ 站点：

1. 目标先做百分号解码，再落到文件系统上比较（`Theft%20Act%201968.md` 对应磁盘上带空格的真实文件名）。
2. 目标里出现未编码的空格判为失效——marked 会在第一个空格处截断链接。
3. 无后缀目标按 docsify 行为补 `.md` 再判断（`#/laws/x` 实际请求 `laws/x.md`）。
4. 指向存在但没有 `.md` 后缀的文件（如 `LICENSE`）判为失效——docsify 渲染时会 404。
5. 锚点（`#x` 与 `file.md#x`）核对目标文件是否真有这个标题。docsify 生成的标题 DOM id 保留中文
   标点，而作者手写锚点按 GitHub 习惯把标点去掉了，两边对不上；站点插件 _media/relative-links.js
   会在渲染后（同页）和落地后（跨页）按"标点全部剔除后同名、否则前缀唯一"还原成真实 id。
   判定用同一套规则，能还原的算活链接（只在告警里说明 GitHub 上点不动），谁都还原不了的才是死链。

除链接外还顺带核对站点外壳（docs/index.html 的 docsify 配置与插件注册）与侧边栏收录率，
因为这三者失效的表现同样是"链接点不动"，但原因在站点而不在内容，为什么必须硬失败见 site_shell。

用法：
    python3 scripts/check-links.py           # 检查全部
    python3 scripts/check-links.py --quiet   # 只输出汇总
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {
    ".git", ".claude", ".crush", ".codex", ".qoder", ".cleanup-backup",
    "node_modules", ".github", "scripts", "exports",
}

LINK_RE = re.compile(r"\[([^\]]*)\]\(\s*([^)]+?)\s*\)")
TITLE_OPEN, TITLE_CLOSE = "\"'(", "\"')"
HEAD_RE = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*$")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def norm_key(s):
    """锚点匹配用的规范化键：只留字母与数字，标点/空格/emoji/大小写一律剔除。

    与 _media/relative-links.js 的 slugKey 一致，两边必须同一套规则：
    站点在渲染后按这个规则把 GitHub 风格的 #锚点 还原成 docsify 的真实标题 id，
    所以校验也要按同一规则判定"能不能救回来"，否则 CI 会拦一批点得动的链接。
    """
    return "".join(c for c in s.lower() if c.isalnum())


def github_slug(text):
    """GitHub 的标题锚点规则，用于区分"站点能救"与"哪儿都对"。"""
    text = re.sub(r"<[^>]+>", "", text.strip().lower())
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text)


def headings_of(filepath, cache):
    """文件里每个标题的 (GitHub 锚点, 规范化键)，按出现顺序；重复标题带 -1/-2 后缀。"""
    if filepath in cache:
        return cache[filepath]
    slugs, keys = [], []
    try:
        content = Path(filepath).read_text(encoding="utf-8")
    except Exception:
        cache[filepath] = (slugs, keys)
        return slugs, keys
    fence, seen = None, {}
    for line in content.splitlines():
        m = FENCE_RE.match(line)
        if m:
            if fence is None:
                fence = m.group(1)[0]
            elif line.strip()[:1] == fence:
                fence = None
            continue
        if fence:
            continue
        h = HEAD_RE.match(line)
        if not h:
            continue
        text = h.group(2)
        slug = github_slug(text)
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        slugs.append(slug if n == 0 else "%s-%d" % (slug, n))
        keys.append(norm_key(text))
    cache[filepath] = (slugs, keys)
    return slugs, keys


def anchor_status(anchor, filepath, cache):
    """判断锚点能否跳到：'exact' 两处都对，'repairable' 只有站点能跳到，None 谁都跳不到。"""
    anchor = unquote(anchor)
    slugs, keys = headings_of(filepath, cache)
    key = norm_key(anchor)
    if not key:
        return None
    if anchor in slugs:
        return "exact"
    if key in keys:
        return "repairable"
    hit = [i for i, k in enumerate(keys) if k.startswith(key)]
    return "repairable" if len(hit) == 1 else None



def find_md_files(root):
    """查找所有 Markdown 文件。"""
    md_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for f in filenames:
            if f.endswith(".md"):
                md_files.append(os.path.join(dirpath, f))
    return md_files


def has_markdown_below(dirpath):
    """目录下（含子目录）是否存在 Markdown。

    没有 README.md 的目录在 docsify 里由 _media/search.js 的目录清单兜底，行为与 GitHub
    一致，因此"目录存在且有内容"就是活链；只有真正空的或拼错的目录才算死链。
    """
    for _root, dirnames, filenames in os.walk(dirpath):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        if any(f.endswith(".md") for f in filenames):
            return True
    return False


def why_dead(filepath, raw, target, from_root):
    """死链原因。裸写法单独报，因为它在 GitHub 上能跳、在站点上却指向仓库根。"""
    if not from_root:
        return "目标文件不存在"
    sibling = os.path.normpath(os.path.join(os.path.dirname(filepath), raw))
    if os.path.isfile(sibling) or os.path.isfile(sibling + ".md") or os.path.isdir(sibling):
        return "缺 ./ 前缀：docsify 按仓库根解析会 404，应写成 ./%s" % raw
    return "目标文件不存在"


def resolve(filepath, link, root):
    """把链接目标解析成浏览器实际会请求的仓库根下路径。

    docsify 的 relativePath 为 false，正文里不带 ./ ../ 的目标一律当仓库根相对；
    ./ 与 ../ 开头的则由 _media/relative-links.js 在渲染后按当前文档目录还原，
    等价于按文件系统相对解析。这里建模的是修复之后的真实行为。
    """
    if link.startswith("/"):
        return os.path.normpath(os.path.join(root, link.lstrip("/"))), True
    if not link.startswith("."):
        return os.path.normpath(os.path.join(root, link)), True
    return os.path.normpath(os.path.join(os.path.dirname(filepath), link)), False


def check_links(md_files, root):
    """检查所有内部链接与锚点，返回 (总数, 失效列表, 告警列表)。"""
    total = 0
    dead = []
    warned = []
    dir_with_md = {}
    headings_cache = {}

    for filepath in md_files:
        try:
            content = Path(filepath).read_text(encoding="utf-8")
        except Exception:
            continue

        rel_path = os.path.relpath(filepath, root)
        in_fence = False

        for lineno, line in enumerate(content.splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            for m in LINK_RE.finditer(line):
                where = f"{rel_path}:{lineno}"
                parts = m.group(2).split(None, 1)
                dest = parts[0]
                if len(parts) > 1:
                    title = parts[1].strip()
                    if not (len(title) > 1 and title[:1] in TITLE_OPEN and title[-1:] in TITLE_CLOSE):
                        total += 1
                        dead.append((where, m.group(2), "目标含未编码空格，marked 会在此截断"))
                        continue

                raw = dest.split("#")[0]
                anchor = dest.split("#", 1)[1] if "#" in dest else ""

                if not raw:
                    # 纯页内锚点。docsify 会把它改写成 #/当前路由?id=…，而标题 DOM id 保留中文
                    # 标点、作者按 GitHub 习惯去掉标点，两边对不上——所以这类链接必须校验，
                    # 否则正文目录整段点不动也没人知道（_media/relative-links.js 负责还原）。
                    if anchor:
                        total += 1
                        status = anchor_status(anchor, filepath, headings_cache)
                        if status is None:
                            dead.append((where, "#" + anchor, "本页没有匹配的标题"))
                        elif status == "repairable":
                            warned.append((where, "#" + anchor, "锚点按 GitHub 规则拼写，站点可自动还原，GitHub 上点不动"))
                    continue

                if raw.startswith(("http://", "https://", "#", "mailto:", "data:")):
                    continue

                total += 1

                # 链接目标是百分号编码的，落到文件系统上之前必须先解码
                target, from_root = resolve(filepath, unquote(raw), root)
                # docsify 把目标当成正文里的 href，浏览器可能带或不带 .md，两种都试
                candidates = [target]
                if not os.path.splitext(target)[1]:
                    candidates.append(target + ".md")

                hit = next((c for c in candidates if os.path.isfile(c)), None)
                if hit is None and os.path.isdir(target):
                    # 目录链接：优先该目录的 README.md，没有则由站点渲染目录清单
                    if target not in dir_with_md:
                        dir_with_md[target] = has_markdown_below(target)
                    if dir_with_md[target]:
                        continue
                if hit is None:
                    dead.append((where, raw, why_dead(filepath, unquote(raw), target, from_root)))
                    continue
                if os.path.splitext(hit)[1].lower() != ".md":
                    dead.append((where, raw, "目标不是 Markdown，docsify 无法渲染"))
                    continue

                if anchor:
                    if "%" in anchor and unquote(anchor) == anchor:
                        warned.append((where, raw, "锚点含孤立的 %，可能被过度编码"))
                    status = anchor_status(anchor, hit, headings_cache)
                    if status is None:
                        dead.append((where, dest, "目标页没有匹配的标题"))
                    elif status == "repairable":
                        warned.append((where, dest, "锚点按 GitHub 规则拼写，站点可自动还原，GitHub 上点不动"))

    return total, dead, warned


def sidebar_coverage(root):
    """核对侧边栏与搜索索引是否收录了索引清单里的每篇文档。

    分母取 docs/_search.json 自己声明的文档清单，而不是重新遍历目录：
    生成器对"什么算内容文档"（reports/、docs/ 不算）的定义只有一份，不会漂移。
    """
    index_path = root / "docs" / "_search.json"
    sidebar = root / "docs" / "_sidebar.md"
    if not index_path.exists() or not sidebar.exists():
        sys.stderr.write("缺少 docs/_search.json 或 docs/_sidebar.md，请先运行 make site-index\n")
        return None, None, True

    docs = json.loads(index_path.read_text(encoding="utf-8"))["docs"]
    linked = set()
    for m in re.finditer(r"\]\(([^)\s]+)\)", sidebar.read_text(encoding="utf-8")):
        target = unquote(m.group(1).split("#")[0])
        if not target or target.startswith(("http://", "https://")):
            continue
        if not target.endswith(".md"):
            target += ".md"
        linked.add(os.path.normpath(target))

    missing = sorted(d["p"] for d in docs if os.path.normpath(d["p"]) not in linked)
    return len(docs), missing, False


def site_shell(root):
    """核对站点外壳：docsify 配置项与插件注册。

    docsify 的 _renderMain 在内容为空时直接 return，既不加载侧边栏也不回调 doneEach。
    所以坏路由一旦拿不到 404 页——配置被删，或 docs/_404.md 自己丢了——该路由上侧边栏
    不渲染、doneEach 不触发，_media/sidebar-tree.js 与 _media/filename-links.js 双双
    静默失效（后者的全库路由清单就取自 .sidebar-nav 的链接，6410 个文件名全部变成点不动）。
    页面看起来仍然正常，只有点进去才发现，故必须在 CI 拦住。

    插件注册同理：index.html 的配置脚本先于插件文件执行，注册只能写成包装函数，
    少一行不报错，只会让对应的整块修复消失。
    """
    html_path = root / "docs" / "index.html"
    if not html_path.exists():
        return ["缺少 docs/index.html"]
    html = html_path.read_text(encoding="utf-8")
    problems = []

    for key, value in (("loadSidebar", "docs/_sidebar.md"), ("notFoundPage", "docs/_404.md")):
        if not re.search(key + r"\s*:\s*['\"]" + re.escape(value) + r"['\"]", html):
            problems.append(f"docs/index.html 未配置 {key}: '{value}'")
        elif not (root / value).exists():
            problems.append(f"缺少 {value}")

    alias = re.search(r"alias\s*:\s*\{([^}]*)\}", html)
    if not alias or "_sidebar" not in alias.group(1):
        problems.append("docs/index.html 缺少 _sidebar.md 的 alias，侧边栏会逐级上溯、每跳都 404")

    for js in sorted((root / "docs" / "_media").glob("*.js")):
        entry = re.search(r"window\.(Docsify\w+)\s*=\s*function", js.read_text(encoding="utf-8"))
        if not entry:
            problems.append(f"docs/_media/{js.name} 未导出 window.DocsifyX 插件入口")
            continue
        name = entry.group(1)
        if f'<script src="_media/{js.name}">' not in html:
            problems.append(f"docs/index.html 未载入 _media/{js.name}")
        if not re.search(r"function\s*\([^)]*\)\s*\{\s*window\." + name + r"\(", html):
            problems.append(f"docs/index.html 的 plugins 未注册 {name}")

    return problems


def main():
    parser = argparse.ArgumentParser(description="按 docsify 路由规则检查内部链接")
    parser.add_argument("--quiet", action="store_true", help="只输出汇总")
    args = parser.parse_args()

    md_files = find_md_files(ROOT)
    total, dead, warned = check_links(md_files, ROOT)

    rate = len(dead) / total * 100 if total else 0

    print(f"内部链接总数: {total}")
    print(f"死链数: {len(dead)}")
    print(f"死链率: {rate:.2f}%")

    if dead and not args.quiet:
        print(f"\n死链列表（共 {len(dead)} 个）:")
        for where, link, why in dead:
            print(f"  {where}  ({link})  — {why}")

    if warned and not args.quiet:
        print(f"\n告警（不计入死链，共 {len(warned)} 个）:")
        for where, link, why in warned[:50]:
            print(f"  {where}  ({link})  — {why}")

    doc_total, missing, index_missing = sidebar_coverage(ROOT)
    if doc_total is not None:
        pct = (doc_total - len(missing)) / doc_total * 100 if doc_total else 100
        print(f"\n侧边栏文档覆盖: {doc_total - len(missing)}/{doc_total} ({pct:.1f}%)")
        if missing and not args.quiet:
            for p in missing[:50]:
                print(f"  未收录: {p}")

    shell = site_shell(ROOT)
    if shell:
        print("\n站点外壳问题:")
        for p in shell:
            print(f"  - {p}")
    elif not args.quiet:
        print("\n站点外壳: docsify 配置与插件注册完整")

    # 2026-07-30 死链已清零；此后按 docsify 规则重新测量，要求严格为 0
    failed = bool(dead) or bool(missing) or index_missing or bool(shell)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
