#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Post-move patches that the generic rewriter cannot infer. Run after `apply`.

    python3 post_patch.py <repo>
"""

import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1])
P = {
    "01-智慧传统": "wiki/01-智慧传统", "02-心智心理": "wiki/02-心智心理", "03-生命科学": "wiki/03-生命科学",
    "04-人文艺术": "wiki/04-人文艺术", "05-实践成长": "wiki/05-实践成长", "06-临床专题": "wiki/06-临床专题",
    "07-行业观察": "industry/07-行业观察", "08-跨领域研究": "research/08-跨领域研究",
}
PNAME = "|".join(P)
LOG = []


def rd(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def wr(rel, text):
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def rep(text, old, new, count=1, label=""):
    n = text.count(old)
    if n != count:
        raise SystemExit("PATCH MISMATCH (%s): expected %d, found %d\n%s" % (label, count, n, old[:120]))
    LOG.append("%s: %d" % (label or old[:60].replace("\n", " "), n))
    return text.replace(old, new)


def pillars_block(text, label):
    m = re.search(r"PILLARS = OrderedDict\(\[|PILLARS = \[", text)
    if not m:
        raise SystemExit("no PILLARS block: " + label)
    end = text.index("]" if "OrderedDict" not in m.group(0) else "])", m.end())
    block = text[m.end(): end]
    new_block, k = re.subn(r"([\"'])(%s)\1" % PNAME, lambda mm: "%s%s%s" % (mm.group(1), P[mm.group(2)], mm.group(1)), block)
    if k < 7:
        raise SystemExit("PILLARS block too small in %s (%d)" % (label, k))
    LOG.append("%s: PILLARS x%d" % (label, k))
    return text[: m.end()] + new_block + text[end:]


def patch_py(rel):
    text = rd(rel)
    orig = text
    before = text
    text = text.replace("Path(__file__).resolve().parents[2]", "Path(__file__).resolve().parents[3]")
    text = re.sub(r"Path\(__file__\)\.resolve\(\)\.parent\.parent\.parent(?!\.parent)", "Path(__file__).resolve().parent.parent.parent.parent", text)
    text = re.sub(r"Path\(__file__\)\.parent\.parent\.parent(?!\.parent)", "Path(__file__).parent.parent.parent.parent", text)
    if text != before:
        LOG.append("%s: repo-root computation" % rel)
    return text, orig


def main():
    scripts_dir = os.path.join(ROOT, "maintaining/Tools/scripts")
    tools_dir = os.path.join(ROOT, "maintaining/Tools/tools")
    py_files = sorted(
        os.path.join(dp, f) for base in (scripts_dir, tools_dir) for dp, dns, fns in os.walk(base)
        if "/archive" not in dp for f in fns if f.endswith(".py")
    )
    for full in py_files:
        rel = os.path.relpath(full, ROOT)
        text, orig = patch_py(rel)
        if text != orig:
            wr(rel, text)

    S = "maintaining/Tools/scripts/"
    T = "maintaining/Tools/tools/"

    # --- readme-stats.py
    rel = S + "readme-stats.py"
    text = pillars_block(rd(rel), rel)
    wr(rel, text)

    # --- citation_coverage.py
    rel = S + "citation_coverage.py"
    wr(rel, pillars_block(rd(rel), rel))

    # --- generate_sidebar_flat.py
    rel = S + "generate_sidebar_flat.py"
    text = pillars_block(rd(rel), rel)
    text = rep(text, 'SIDEBAR_PATH = REPO_ROOT / "Web" / "docs" / "_sidebar.md"',
               'SIDEBAR_PATH = REPO_ROOT / "app" / "Web" / "docs" / "_sidebar.md"', label=rel + " sidebar path")
    wr(rel, text)

    # --- generate_sidebar.py (tools)
    rel = T + "generate_sidebar.py"
    text = pillars_block(rd(rel), rel)
    text = rep(text, 'output_path = PROJECT_ROOT / "Web" / "docs" / "_sidebar.md"',
               'output_path = PROJECT_ROOT / "app" / "Web" / "docs" / "_sidebar.md"', label=rel + " sidebar path")
    wr(rel, text)

    # --- generate_index.py
    rel = S + "generate_index.py"
    text = rd(rel)
    text = rep(text, "SKIP_PREFIXES = ('Web/', 'Tools/', '规范/')",
               "SKIP_PREFIXES = ('app/', 'maintaining/', 'reference/data/', 'reference/qa-corpus/',\n"
               "                 'reference/output/', 'playground/')", label=rel + " skip prefixes")
    m = re.search(r"CATEGORY_MAP = \{.*?\n\}", text, re.S)
    if not m:
        raise SystemExit("no CATEGORY_MAP")
    new_map = "CATEGORY_MAP = {\n" + "".join("    '%s': %s,\n" % (v, old) for old, v in [
        ("'智慧传统与身心修持'", P["01-智慧传统"]), ("'心智与心理学'", P["02-心智心理"]), ("'生物科学'", P["03-生命科学"]),
        ("'人文艺术'", P["04-人文艺术"]), ("'实践与成长'", P["05-实践成长"]), ("'临床专题'", P["06-临床专题"]),
        ("'行业观察'", P["07-行业观察"]),
    ]) + "}"
    text = text[: m.start()] + new_map + text[m.end():]
    text = rep(text, """    parts = path.relative_to(REPO_ROOT).parts
    if parts:
        return CATEGORY_MAP.get(parts[0], parts[0])
    return '知识库'""", """    parts = path.relative_to(REPO_ROOT).parts
    if parts and parts[0] in ('wiki', 'industry', 'research') and len(parts) > 1:
        parts = parts[:2]
    if parts:
        return CATEGORY_MAP.get('/'.join(parts), '/'.join(parts))
    return '知识库'""", label=rel + " category lookup")
    wr(rel, text)
    LOG.append(rel + ": CATEGORY_MAP")

    # --- structural_audit.py
    rel = S + "structural_audit.py"
    text = rd(rel)
    text = rep(text, '''CONTENT_ROOTS = [d for d in ["01-智慧传统", "02-心智心理",
                             "03-生命科学", "04-人文艺术",
                             "05-实践成长", "06-临床专题",
                             "07-行业观察"]
                  if (ROOT / d).exists()]''', '''CONTENT_ROOTS = [d for d in ["wiki/01-智慧传统", "wiki/02-心智心理",
                             "wiki/03-生命科学", "wiki/04-人文艺术",
                             "wiki/05-实践成长", "wiki/06-临床专题",
                             "industry/07-行业观察"]
                  if (ROOT / d).exists()]''', label=rel + " content roots")
    text = rep(text, '''def leaf_md_count(d: Path) -> int:''', '''def content_rel(d: Path) -> Path:
    """Path relative to the pillar's parent dir (wiki/ or industry/)."""
    return d.relative_to(ROOT / d.relative_to(ROOT).parts[0])


def leaf_md_count(d: Path) -> int:''', label=rel + " content_rel")
    text = rep(text, "    rel = d.relative_to(ROOT)\n", "    rel = content_rel(d)\n", count=4, label=rel + " relative paths")
    text = rep(text, 'base06 = ROOT / "06-临床专题"', 'base06 = ROOT / "wiki" / "06-临床专题"', label=rel + " base06")
    text = rep(text, 'base02 = ROOT / "02-心智心理"', 'base02 = ROOT / "wiki" / "02-心智心理"', label=rel + " base02")
    wr(rel, text)

    # --- content_index_builder.py
    rel = T + "content_index_builder.py"
    text = rd(rel)
    text = rep(text, "PROJECT_ROOT = TOOLS_DIR.parent.resolve()", "PROJECT_ROOT = TOOLS_DIR.parent.parent.resolve()", label=rel + " root")
    text = rep(text, 'DATA_DIR = TOOLS_DIR / "data"', 'DATA_DIR = PROJECT_ROOT / "reference" / "data"', label=rel + " data dir")
    m = re.search(r"PILLAR_LABELS = \{.*?\n\}", text, re.S)
    if not m:
        raise SystemExit("no PILLAR_LABELS")
    text = text[: m.start()] + '''PILLAR_LABELS = {
    ".": "Root 根目录",
    "wiki": "Wiki 知识库",
    "industry": "Industry 行业观察",
    "research": "Research 跨领域研究",
    "skills": "Agent Skills 技能",
    "career": "Career 职业内容",
    "book": "Books 书系",
    "reference": "Reference 参考资料",
    "maintaining": "Maintaining 维护与治理",
    "gtm": "GTM",
    "app": "App 站点与应用",
}''' + text[m.end():]
    LOG.append(rel + ": PILLAR_LABELS")
    wr(rel, text)

    # --- word_count.py
    rel = T + "word_count.py"
    text = rd(rel)
    text = rep(text, "DATA_DIR = SCRIPT_DIR.parent / 'data'", "DATA_DIR = SCRIPT_DIR.parent.parent / 'reference' / 'data'", label=rel + " data dir")
    text = rep(text, "root_path = SCRIPT_DIR.parent.parent.resolve()", "root_path = SCRIPT_DIR.parent.parent.parent.resolve()", label=rel + " root")
    wr(rel, text)

    # --- Knowledge_Base_Explorer.js
    rel = T + "Knowledge_Base_Explorer.js"
    text = rd(rel)
    text = rep(text, "const DATA_URL = '../data/content_index.json';",
               "const DATA_URL = '../../../reference/data/content_index.json';", label=rel + " data url")
    wr(rel, text)

    # --- ci_lint_metadata.py
    rel = S + "ci_lint_metadata.py"
    text = rd(rel)
    text = rep(text, """    # only lint content files under the 8 pillars (6 core + 2 cross-domain layers)
    files = [f for f in files if re.match(r'^0[1-8]-', f)]""",
              """    # only lint content files: wiki/industry/research pillars plus skills/ and career/ (extracted from pillars)
    files = [f for f in files if re.match(r'^(wiki/0[1-6]|industry/07|research/08|skills/0[1-8]|career/0[1-8])-', f)]""",
              label=rel + " content filter")
    wr(rel, text)

    # --- .gitignore
    rel = ".gitignore"
    text = rd(rel)
    for old, new in [
        ("Web/visualization/.playwright-cli/", "app/Web/visualization/.playwright-cli/"),
        ("Web/visualization/node_modules/", "app/Web/visualization/node_modules/"),
        ("Web/site/", "app/Web/site/"),
        ("Web/assets/vibe_images/", "app/Web/assets/vibe_images/"),
        ("Tools/logs/", "maintaining/Tools/logs/"),
        ("Tools/reports/LINK_CHECK_REPORT.md", "maintaining/Tools/reports/LINK_CHECK_REPORT.md"),
        ("Tools/reports/quality_report.json", "maintaining/Tools/reports/quality_report.json"),
    ]:
        text = rep(text, "\n" + old + "\n", "\n" + new + "\n", label=".gitignore " + old)
    wr(rel, text)

    # --- docsify search namespaces
    rel = "app/Web/docs/index.html"
    text = rd(rel)
    text, k = re.subn(r"(['\"])/(0[1-8]-(?:%s))(['\"])" % PNAME, lambda mm: "%s/%s%s" % (mm.group(1), P[mm.group(2)], mm.group(3)), text)
    if k != 7:
        raise SystemExit("docsify pathNamespaces: expected 7, replaced %d" % k)
    LOG.append("%s: pathNamespaces x%d" % (rel, k))
    wr(rel, text)

    print("\n".join(LOG))
    print("patched python files scanned: %d" % len(py_files))


if __name__ == "__main__":
    main()
