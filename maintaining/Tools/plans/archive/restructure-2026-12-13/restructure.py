#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-off restructure helper for peace-lab-database (lives outside the repo).

    python3 restructure.py plan    <repo>
    python3 restructure.py dry-run <repo>
    python3 restructure.py apply   <repo>
    python3 restructure.py verify  <repo>
"""

import json
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter, defaultdict
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, "manifest.json")
SNAPSHOT = os.path.join(HERE, "snapshot.json")
CHANGED = os.path.join(HERE, "changed.tsv")

PILLARS = [
    "01-智慧传统", "02-心智心理", "03-生命科学", "04-人文艺术",
    "05-实践成长", "06-临床专题", "07-行业观察", "08-跨领域研究",
]
COURSE2 = "02-心智心理/冥想/直接认知冥想课程/02-Course2-导师"
COURSE2_NEW = "wiki/" + COURSE2
BBQ = COURSE2 + "/带练脚本/烧烤冥想"
PLACEHOLDER_OLD = COURSE2 + "/身心充电宝"
PLACEHOLDER = COURSE2_NEW + "/身心充电宝"

TOP_DIR_MOVES = [
    ("01-智慧传统", "wiki/01-智慧传统"),
    ("02-心智心理", "wiki/02-心智心理"),
    ("03-生命科学", "wiki/03-生命科学"),
    ("04-人文艺术", "wiki/04-人文艺术"),
    ("05-实践成长", "wiki/05-实践成长"),
    ("06-临床专题", "wiki/06-临床专题"),
    ("07-行业观察", "industry/07-行业观察"),
    ("08-跨领域研究", "research/08-跨领域研究"),
    ("置顶-身心充电宝", PLACEHOLDER),
    ("高性价比人生指南", "book/高性价比人生指南"),
    ("GTM", "gtm"),
    ("规范", "maintaining/规范"),
    ("Tools/data", "reference/data"),
    ("Tools/qa-corpus", "reference/qa-corpus"),
    ("Tools/output", "reference/output"),
    ("Tools", "maintaining/Tools"),
    ("Web", "app/Web"),
    ("学习路径", "reference/学习路径"),
    ("项目", "reference/项目"),
]
FILE_MOVES = [
    ("PRODUCT.md", "maintaining/PRODUCT.md"),
    ("cross-references.md", "maintaining/cross-references.md"),
    ("INDEX.md", "wiki/INDEX.md"),
    ("焦虑专题索引.md", "wiki/焦虑专题索引.md"),
    ("skills-index.md", "skills/INDEX.md"),
    ("skills-lock.json", "skills/skills-lock.json"),
]
CAREER_DIRS = [
    "02-心智心理/冥想/基础/专业执业",
    "01-智慧传统/瑜伽/职业与商业",
    BBQ + "/商业化",
    BBQ + "/运营手册",
    BBQ + "/课程交付",
    "02-心智心理/心理学/应用心理/心理自媒体",
    "05-实践成长/个人发展/超级个体",
    "05-实践成长/个人发展/职业规划",
    "05-实践成长/个人发展/职业吸引力",
    "05-实践成长/个人发展/职场表达",
    "05-实践成长/个人发展/社交媒体",
    "05-实践成长/个人发展/直播带货",
    "02-心智心理/心理学/应用心理/职业心理学",
    "02-心智心理/心理学/应用心理/职业倦怠",
    "02-心智心理/心理学/应用心理/职场心理危机",
    "02-心智心理/冥想/临床/临床病症/职业倦怠",
]
NEW_EMPTY_DIRS = ["playground"]
NOT_SKILLS = {"Dating_Communication_Skills.md"}

WALK_SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".cache"}
TEXT_EXT = {".md", ".markdown", ".html", ".htm", ".yml", ".yaml", ".json", ".py", ".js", ".mjs", ".txt", ".xml", ".css", ".toml", ".sh"}
SKIP_BASENAMES = {"skills-lock.json"}
# Historical material: moved as-is, content never rewritten (describes past states).
SKIP_DIRS = [
    ".hallmark", ".impeccable", ".mimosa", ".v2c", ".video_agent", ".qoder",
    "Tools/scripts/archive", "Tools/data", "Tools/output", "Tools/qa-corpus",
    "book/audits/baseline_2026-11-24",
]

RE_INLINE = re.compile(r'''\]\(\s*(<[^>\s]*>|[^)\s]+)(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)''')
RE_REFDEF = re.compile(r"(?m)^(\s{0,3}\[[^\]]+\]:[ \t]*)(<[^>\s]*>|\S+)")
RE_HTML = re.compile(r"""(\b(?:href|src)\s*=\s*)(["'])(.*?)\2""")
RE_LABEL = re.compile(r"\[((?:[^\]\\]|\\.)*)\]\(")
EXTERNAL = ("http://", "https://", "mailto:", "javascript:", "data:", "ftp://", "tel:", "//")

BOUND_BEFORE = r"(?<![\w\-])"
GUARDS = "".join("(?<!%s/)" % n for n in ("career", "skills", "wiki", "industry", "research", "maintaining", "reference", "app"))
DIR_AFTER = r"(?=/|(?=[\s`'\"<)\]}|，。；：、*,;:>])|$)"

GENERIC = [
    ("Tools/data", "reference/data", r"(?=/)"),
    ("Tools/qa-corpus", "reference/qa-corpus", r"(?=/)"),
    ("Tools/output", "reference/output", r"(?=/)"),
    ("Tools", "maintaining/Tools", r"(?=/(?:scripts|tools|plans|reports|data|output|qa-corpus)(?:/|\b)|/INDEX\.md\b|/CHANGELOG\.md\b)|(?<=`)Tools(?=/`)"),
    ("Web", "app/Web", r"(?=/(?:assets|docs|visualization|可视化)(?:/|\b)|/index\.html\b|/landing\.md\b|/INDEX\.md\b)|(?<=`)Web(?=/`)"),
    ("学习路径", "reference/学习路径", r"(?=/(?:[A-Za-z_]+\.md|INDEX\.md|\.pages)\b)|(?<=`)学习路径(?=/`)"),
    ("项目", "reference/项目", r"(?=/(?:peace-lab|master-of-solitude|四格漫画盲盒App)(?:/|\b)|/INDEX\.md\b|/\.pages\b)|(?<=`)项目(?=/`)"),
    ("规范", "maintaining/规范", r"(?=/[A-Za-z_]+\.md\b)|(?<=`)规范(?=/`)"),
    ("GTM", "gtm", r"(?=/(?:index\.html|PRODUCT\.md|fonts)(?:/|\b))|(?<=`)GTM(?=/`)"),
    ("01-智慧传统", "wiki/01-智慧传统", r"(?=/)|(?<=`)01-智慧传统(?=/`)"),
    ("02-心智心理", "wiki/02-心智心理", r"(?=/)|(?<=`)02-心智心理(?=/`)"),
    ("03-生命科学", "wiki/03-生命科学", r"(?=/)|(?<=`)03-生命科学(?=/`)"),
    ("04-人文艺术", "wiki/04-人文艺术", r"(?=/)|(?<=`)04-人文艺术(?=/`)"),
    ("05-实践成长", "wiki/05-实践成长", r"(?=/)|(?<=`)05-实践成长(?=/`)"),
    ("06-临床专题", "wiki/06-临床专题", r"(?=/)|(?<=`)06-临床专题(?=/`)"),
    ("07-行业观察", "industry/07-行业观察", r"(?=/)|(?<=`)07-行业观察(?=/`)"),
    ("08-跨领域研究", "research/08-跨领域研究", r"(?=/)|(?<=`)08-跨领域研究(?=/`)"),
]
# Historical reports/plans: rewrite link syntax only (keep the narrative as written).
LINK_ONLY_PREFIXES = ["Tools/reports/", "Tools/plans/"]


def sh(args, cwd, check=True):
    r = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = (r.stdout or "").strip()
    if check and r.returncode != 0:
        raise SystemExit("command failed (%s): %s\n%s" % (r.returncode, " ".join(args), out))
    return out


def walk_files(root):
    files = []
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in WALK_SKIP_DIRS)
        for fn in fns:
            files.append(os.path.relpath(os.path.join(dp, fn), root).replace(os.sep, "/"))
    return sorted(files)


def find_skills(files):
    dirs, sfiles = set(), []
    for f in files:
        parts = f.split("/")
        if parts[0] in PILLARS and "技能" in parts[1:-1]:
            dirs.add("/".join(parts[: parts.index("技能", 1) + 1]))
    for f in files:
        parts = f.split("/")
        if parts[0] not in PILLARS or not f.endswith(".md"):
            continue
        if any(f.startswith(d + "/") for d in dirs):
            continue
        if "skill" in parts[-1].lower() and not any(parts[-1].endswith(x) for x in NOT_SKILLS):
            sfiles.append(f)
    return sorted(dirs), sorted(sfiles)


def is_skipped(p):
    if posixpath.basename(p) in SKIP_BASENAMES:
        return True
    if any(p == s or p.startswith(s + "/") for s in SKIP_DIRS):
        return True
    return in_historical(p) and not is_link_only(p)


def is_link_only(p):
    return ext_of(p) == ".md" and any(p.startswith(x) for x in LINK_ONLY_PREFIXES) and "/archive/" not in p


def in_historical(p):
    return any(p.startswith(x) for x in LINK_ONLY_PREFIXES)


def path_set(files):
    s = set()
    for f in files:
        s.add(f)
        parts = f.split("/")
        for i in range(1, len(parts)):
            s.add("/".join(parts[:i]))
    return s


def under(f, d):
    return f == d or f.startswith(d + "/")


class Mover:
    def __init__(self, files):
        self.skill_dirs, self.skill_files = find_skills(files)
        self.file_map = dict(FILE_MOVES)
        for f in self.skill_files:
            self.file_map[f] = "skills/" + f
        skill_moves = [(d, "skills/" + d[: -len("/技能")]) for d in self.skill_dirs]
        career_moves = [(d, "career/" + d) for d in CAREER_DIRS]
        self.moves = skill_moves + career_moves + TOP_DIR_MOVES
        self.prefix = sorted(self.moves, key=lambda x: -len(x[0]))
        self.specific = sorted(
            [(o, n, True) for o, n in skill_moves + career_moves] + [(f, "skills/" + f, False) for f in self.skill_files],
            key=lambda x: -len(x[0]),
        )
        self.validate(files)

    def validate(self, files):
        problems = []
        for src, _ in FILE_MOVES:
            if src not in files:
                problems.append("missing file: " + src)
        for src, _ in self.moves:
            if not any(under(f, src) for f in files):
                problems.append("missing dir: " + src)
        if problems:
            raise SystemExit("PLAN INVALID:\n  " + "\n  ".join(problems))

    def relocate(self, p):
        if p in self.file_map:
            return self.file_map[p]
        for old, new in self.prefix:
            if under(p, old):
                return new + p[len(old):]
        return p

    def map_plain_path(self, core):
        if core in self.file_map:
            return self.file_map[core]
        for old, new in self.prefix:
            if under(core, old):
                return new + core[len(old):]
        return None


class Ctx:
    def __init__(self, mover, pre, post, slug=""):
        self.mover, self.pre, self.post, self.slug = mover, pre, post, slug
        self.stats = Counter()
        self.issues = []
        self.expect = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # p_new -> url -> [expected_valid, total]
        self.samples = defaultdict(list)
        self.changed = []


def sample(ctx, rule, p_old, text, s, e, new, cap=4):
    lst = ctx.samples[rule]
    if len(lst) < cap:
        ctx.samples[rule].append("%s | …%s ⟶ %s…" % (
            p_old, text[max(0, s - 34): s].replace("\n", "⏎"), (new + text[e: e + 20]).replace("\n", "⏎")))


def resolve_old(p_old, core):
    base = posixpath.dirname(p_old) or "."
    return posixpath.normpath(posixpath.join(base, core))


def rewrite_url(url, p_old, p_new, ctx, gh):
    """Return (new_url_or_None, expected_valid_or_None)."""
    if not url or url.startswith("#"):
        return None, None
    low = url.lower()
    m = re.search(r"[#?]", url)
    path_part, rest = (url[: m.start()], url[m.start():]) if m else (url, "")
    had_pct = "%" in path_part
    decoded = unquote(path_part) if had_pct else path_part
    trailing = decoded.endswith("/")
    core = decoded[:-1] if trailing else decoded
    kind = None
    valid_before = False
    ok_after = None
    if low.startswith(EXTERNAL):
        ctx.stats["links_external"] += 1
        if gh and low.startswith(gh):
            tail = decoded[len(gh):]
            if tail.split("/", 1)[0] in ("blob", "tree", "raw", "blame", "embed"):
                segs = tail.split("/", 2)
                if len(segs) == 3 and not segs[2].startswith("/"):
                    t_new = ctx.mover.relocate(segs[2])
                    if t_new != segs[2]:
                        kind = "github_permalink"
                        new_core = decoded[: len(decoded) - len(segs[2])] + t_new
                    else:
                        return None, None
                else:
                    return None, None
            else:
                return None, None
        else:
            return None, None
    elif core.startswith("/"):
        target = posixpath.normpath(core[1:])
        if target in (".", "..") or target.startswith("../"):
            return None, None
        t_new = ctx.mover.relocate(target)
        valid_before = target in ctx.pre
        if t_new == target:
            return None, valid_before
        new_core = "/" + t_new
        ok_after = t_new in ctx.post
        kind = "root_relative"
    else:
        if not core or core == ".":
            return None, None
        if re.match(r"^[A-Za-z]:[\\/]", core):
            return None, None
        target = resolve_old(p_old, core)
        if target == "." or target.startswith("../"):
            return None, None
        t_new = ctx.mover.relocate(target)
        if t_new == target and p_new == p_old:
            return None, target in ctx.pre
        if target in ctx.pre:
            valid_before = True
            base_new = posixpath.dirname(p_new) or "."
            rel = posixpath.relpath(t_new, base_new)
            if core.startswith("./") and not rel.startswith("."):
                rel = "./" + rel
            new_core = rel
            ok_after = posixpath.normpath(posixpath.join(base_new, rel)) in ctx.post
            kind = "relative_resolved"
        else:
            core2 = core[2:] if core.startswith("./") else core
            mapped = ctx.mover.map_plain_path(core2)
            if mapped is None:
                ctx.stats["links_unresolved_untouched"] += 1
                return None, False
            new_core = mapped
            kind = "relative_textual"
    if trailing:
        new_core += "/"
    new_path = quote(new_core, safe="/-._~!$&'()*+,;=:@") if had_pct else new_core
    new_url = new_path + rest
    ctx.stats["links_rewritten"] += 1
    ctx.stats["link_" + kind] += 1
    ctx.stats["links_valid_before_rewritten" if valid_before else "links_invalid_before_rewritten"] += 1
    expected = bool(ok_after) if ok_after is not None else valid_before
    if valid_before and not ok_after:
        ctx.issues.append("WOULD BREAK: %s -> %s : %s => %s" % (p_old, p_new, url, new_url))
    return new_url, expected


def iter_link_spans(text):
    spans = []
    for m in RE_INLINE.finditer(text):
        tok = m.group(1)
        if tok.startswith("<") and tok.endswith(">") and len(tok) > 2:
            spans.append((m.start(1) + 1, m.end(1) - 1, tok[1:-1]))
        else:
            spans.append((m.start(1), m.end(1), tok))
    for m in RE_REFDEF.finditer(text):
        tok = m.group(2)
        if tok.startswith("<") and tok.endswith(">") and len(tok) > 2:
            spans.append((m.start(2) + 1, m.end(2) - 1, tok[1:-1]))
        else:
            spans.append((m.start(2), m.end(2), tok))
    for m in RE_HTML.finditer(text):
        spans.append((m.start(3), m.end(3), m.group(3)))
    out, pos = [], -1
    for s, e, u in sorted(spans):
        if s < pos:
            continue
        out.append((s, e, u))
        pos = e
    return out


def rewrite_text(text, p_old, p_new, ctx, gh, with_plain=True):
    spans = []
    for s, e, url in iter_link_spans(text):
        new, expected = rewrite_url(url, p_old, p_new, ctx, gh)
        if expected is not None:
            rec = ctx.expect[p_new][new if new is not None else url]
            rec[0] += 1 if expected else 0
            rec[1] += 1
        if new is not None and new != url:
            spans.append((s, e, new))
            sample(ctx, "links", p_old, text, s, e, new, cap=40)
    n_links = len(spans)
    # Link labels and image alt text stay as written: protect them from the plain-text pass.
    for m in RE_LABEL.finditer(text):
        ls, le = m.start() + 1, m.end() - 2
        if le > ls and all(le <= s or ls >= e for s, e, _ in spans):
            spans.append((ls, le, None))
    out, pos, tokens = [], 0, []
    for s, e, new in sorted(spans):
        if s < pos:
            continue
        out.append(text[pos:s])
        out.append("\x00%d\x00" % len(tokens))
        tokens.append(new if new is not None else text[s:e])
        pos = e
    out.append(text[pos:])
    prot = "".join(out)
    n_plain = 0
    for old, new, is_dir in (ctx.mover.specific if with_plain else []):
        after = DIR_AFTER if is_dir else r"(?![\w/.\-])"
        pat = re.compile(BOUND_BEFORE + GUARDS + re.escape(old) + after)

        def sub(m, new=new):
            sample(ctx, "specific", p_old, prot, m.start(), m.end(), new)
            return new
        prot, k = pat.subn(sub, prot)
        n_plain += k
    for old, new, look in (GENERIC if with_plain else []):
        pat = re.compile(BOUND_BEFORE + GUARDS + re.escape(old) + look)

        def sub2(m, new=new, rule=old):
            sample(ctx, "generic:" + rule, p_old, prot, m.start(), m.end(), new)
            return new
        prot, k = pat.subn(sub2, prot)
        n_plain += k
        ctx.stats["plain_" + old] += k
    for i, tok in enumerate(tokens):
        prot = prot.replace("\x00%d\x00" % i, tok)
    return prot, n_links, n_plain


def ext_of(p):
    return posixpath.splitext(p)[1].lower()


def scan(root, files, ctx, gh, write=False, moved=False):
    for p_old in files:
        if ext_of(p_old) not in TEXT_EXT or is_skipped(p_old):
            continue
        p_new = ctx.mover.relocate(p_old)
        path = os.path.join(root, p_new if (write or moved) else p_old)
        try:
            with open(path, "rb") as fh:
                data = fh.read()
        except OSError:
            ctx.stats["read_error"] += 1
            continue
        text = data.decode("utf-8", errors="surrogateescape")
        new_text, n_links, n_plain = rewrite_text(text, p_old, p_new, ctx, gh, with_plain=not is_link_only(p_old))
        ctx.stats["files_scanned"] += 1
        if n_links or n_plain:
            ctx.changed.append((p_old, p_new, n_links, n_plain, ext_of(p_old)))
            ctx.stats["files_changed"] += 1
        if write and new_text != text:
            with open(path, "rb") as fh:
                if fh.read() != data:
                    ctx.issues.append("CONCURRENT CHANGE, not written: " + p_new)
                    continue
            tmp = path + ".restructure-tmp"
            with open(tmp, "wb") as fh:
                fh.write(new_text.encode("utf-8", errors="surrogateescape"))
            os.replace(tmp, path)
    return ctx


def report(ctx, verbose=True):
    st = ctx.stats
    plains = sum(v for k, v in st.items() if k.startswith("plain_"))
    print("files scanned: %d | files to change: %d" % (st["files_scanned"], st["files_changed"]))
    print("links rewritten: %d  (root-relative %d, relative-resolved %d, relative-textual %d, github-permalink %d)" % (
        st["links_rewritten"], st["link_root_relative"], st["link_relative_resolved"], st["link_relative_textual"], st["link_github_permalink"]))
    print("  valid before move: %d | already broken before: %d" % (st["links_valid_before_rewritten"], st["links_invalid_before_rewritten"]))
    print("plain-text path mentions rewritten: %d" % plains)
    print("  " + ", ".join("%s=%d" % (k[6:], v) for k, v in sorted(st.items()) if k.startswith("plain_")))
    print("unresolved relative links left untouched: %d" % st["links_unresolved_untouched"])
    by_ext, by_top = Counter(), Counter()
    for p_old, p_new, nl, npl, ext in ctx.changed:
        by_ext[ext] += 1
        by_top[p_new.split("/")[0]] += 1
    print("changed files by extension: " + ", ".join("%s=%d" % kv for kv in by_ext.most_common()))
    print("changed files by destination: " + ", ".join("%s=%d" % kv for kv in by_top.most_common()))
    print("ISSUES: %d" % len(ctx.issues))
    for line in ctx.issues[:40]:
        print("  " + line)
    if verbose:
        print("\nNON-MARKDOWN files that change:")
        for p_old, p_new, nl, npl, ext in ctx.changed:
            if ext != ".md":
                print("  %s  [links=%d plain=%d]  ->  %s" % (p_old, nl, npl, p_new))


def skipped_impact(root, files, ctx):
    """Count links inside never-rewritten files that are valid now and point at moved targets."""
    mv = ctx.mover
    hit = Counter()
    for p in files:
        if ext_of(p) not in TEXT_EXT or not is_skipped(p):
            continue
        try:
            with open(os.path.join(root, p), "rb") as fh:
                text = fh.read().decode("utf-8", errors="surrogateescape")
        except OSError:
            continue
        for s, e, url in iter_link_spans(text):
            low = url.lower()
            if not url or url.startswith("#") or low.startswith(EXTERNAL):
                continue
            core = url.split("#")[0].split("?")[0]
            dec = unquote(core) if "%" in core else core
            target = posixpath.normpath(dec[1:]) if dec.startswith("/") else resolve_old(p, dec)
            if target in ctx.pre and mv.relocate(target) != target:
                hit["/".join(p.split("/")[:2])] += 1
    print("links inside skipped (historical) files that point at moved targets: %d  %s" % (sum(hit.values()), dict(hit)))


def cmd_plan(root, files):
    mv = Mover(files)
    print("skill dirs:")
    for d in mv.skill_dirs:
        print("  %-84s %3d files" % (d, sum(1 for f in files if f.startswith(d + "/"))))
    print("skill files (loose): %d" % len(mv.skill_files))
    for f in mv.skill_files:
        print("  " + f)
    print("career dirs:")
    for d in CAREER_DIRS:
        print("  %-84s %3d files" % (d, sum(1 for f in files if under(f, d))))
    print("top-level / file moves:")
    for o, n in TOP_DIR_MOVES:
        print("  %-22s -> %-66s %5d files" % (o, n, sum(1 for f in files if under(f, o))))
    for o, n in FILE_MOVES:
        print("  %-22s -> %s" % (o, n))


def preflight_moves(root, mv, files):
    present = set(files)
    problems = []
    for src, _ in list(FILE_MOVES) + mv.moves:
        if not os.path.lexists(os.path.join(root, src)):
            problems.append("source missing on disk: " + src)
    for src, dst in list(FILE_MOVES) + mv.moves:
        if src == "GTM" or src == "置顶-身心充电宝":
            continue
        if os.path.lexists(os.path.join(root, dst)):
            problems.append("destination already exists: " + dst)
    for dst in ["skills/" + f for f in mv.skill_files]:
        if os.path.lexists(os.path.join(root, dst)):
            problems.append("destination already exists: " + dst)
    ph = os.path.join(root, PLACEHOLDER_OLD)
    if os.path.isdir(ph):
        left = [x for x in os.listdir(ph) if x != ".DS_Store"]
        if left:
            problems.append("placeholder not empty: " + PLACEHOLDER)
    for name in ("wiki", "industry", "research", "skills", "career", "reference", "app", "maintaining", "gtm", "playground", "gtm.__tmp"):
        if os.path.lexists(os.path.join(root, name)) and not (name == "gtm"):
            problems.append("new top-level name already exists: " + name)
    staged = sh(["git", "diff", "--cached", "--name-only"], root)
    if staged:
        problems.append("index has staged changes (%d paths); commit or unstage first" % len(staged.splitlines()))
    if problems:
        raise SystemExit("PREFLIGHT FAILED:\n  " + "\n  ".join(problems))


def lexists(root, p):
    return os.path.lexists(os.path.join(root, p))


def do_moves(root, mv):
    """Idempotent: a step is skipped when its source is gone and its destination exists."""
    steps = [0]

    def parents(p):
        return [posixpath.join(*p.split("/")[:i]) for i in range(1, len(p.split("/")))]

    def move1(src, dst):
        if not lexists(root, src):
            if lexists(root, dst):
                print("  already moved: %s" % src)
                return
            raise SystemExit("move source missing: " + src)
        if lexists(root, dst):
            raise SystemExit("move destination already exists: %s" % dst)
        git_mv(root, src, dst)
        steps[0] += 1

    dirs = set()
    for src, dst in mv.moves + FILE_MOVES:
        dirs.update(parents(dst))
    for d in ["skills/" + f for f in mv.skill_files]:
        dirs.update(parents(d))
    for d in sorted(dirs, key=lambda x: (x.count("/"), x)):
        os.makedirs(os.path.join(root, d), exist_ok=True)

    for d in mv.skill_dirs:
        move1(d, "skills/" + d[: -len("/技能")])
    for f in mv.skill_files:
        move1(f, "skills/" + f)
    for d in CAREER_DIRS:
        move1(d, "career/" + d)
    tm = dict(TOP_DIR_MOVES)
    for name in ["Tools/data", "Tools/qa-corpus", "Tools/output", "01-智慧传统", "02-心智心理", "03-生命科学",
                 "04-人文艺术", "05-实践成长", "06-临床专题", "07-行业观察", "08-跨领域研究"]:
        move1(name, tm[name])

    # 置顶-身心充电宝 replaces an empty placeholder folder inside Course 2.
    src, dst = "置顶-身心充电宝", PLACEHOLDER
    if lexists(root, src):
        ph = os.path.join(root, dst)
        if os.path.isdir(ph):
            for x in os.listdir(ph):
                if x == ".DS_Store":
                    os.remove(os.path.join(ph, x))
            os.rmdir(ph)
        elif lexists(root, dst):
            raise SystemExit("destination already exists: " + dst)
        git_mv(root, src, dst)
        steps[0] += 1
    elif not lexists(root, dst):
        raise SystemExit("move source missing: " + src)
    else:
        print("  already moved: %s" % src)

    for name in ["高性价比人生指南", "规范", "Tools", "Web", "学习路径", "项目"]:
        move1(name, tm[name])

    if lexists(root, "GTM"):
        if lexists(root, "gtm.__tmp"):
            raise SystemExit("leftover gtm.__tmp")
        git_mv(root, "GTM", "gtm.__tmp")
        git_mv(root, "gtm.__tmp", "gtm")
        steps[0] += 1
    elif lexists(root, "gtm.__tmp"):
        git_mv(root, "gtm.__tmp", "gtm")
        steps[0] += 1
    elif not lexists(root, "gtm"):
        raise SystemExit("move source missing: GTM")
    else:
        print("  already moved: GTM")

    for o, n in FILE_MOVES:
        move1(o, n)
    for d in NEW_EMPTY_DIRS:
        os.makedirs(os.path.join(root, d), exist_ok=True)
    print("git mv steps performed: %d" % steps[0])


def git_mv(root, src, dst):
    sh(["git", "mv", src, dst], root)


def github_base(root):
    try:
        url = sh(["git", "remote", "get-url", "origin"], root, check=False)
    except SystemExit:
        return None
    m = re.match(r"(?:https://(?:[^@/]+@)?github\.com/|git@github\.com:)([^/]+)/([^/]+?)(?:\.git)?/?$", url.strip())
    return ("https://github.com/%s/%s/" % (m.group(1), m.group(2))) if m else None


def cmd_apply(root):
    files = walk_files(root)
    mv = Mover(files)
    pre = path_set(files)
    post = set(mv.relocate(p) for p in pre) | set(NEW_EMPTY_DIRS)
    gh = github_base(root)
    preflight_moves(root, mv, files)
    print("== pre-flight simulation ==")
    ctx = scan(root, files, Ctx(mv, pre, post), gh)
    report(ctx, verbose=False)
    if ctx.issues:
        raise SystemExit("Pre-flight found would-break links; aborting before any move.")
    with open(SNAPSHOT, "w") as fh:
        json.dump({"files": files, "gh": gh}, fh, ensure_ascii=False)
    print("\n== moving ==")
    do_moves(root, mv)
    print("\n== rewriting ==")
    ctx2 = scan(root, files, Ctx(mv, pre, post), gh, write=True)
    report(ctx2)
    with open(MANIFEST, "w") as fh:
        json.dump(ctx2.expect, fh, ensure_ascii=False)
    print("\n== verifying ==")
    cmd_verify(root)


def cmd_resume(root):
    """Finish an interrupted apply: remaining moves, then simulate, rewrite and verify."""
    with open(SNAPSHOT) as fh:
        snap = json.load(fh)
    files, gh = snap["files"], snap["gh"]
    mv = Mover(files)
    pre = path_set(files)
    post = set(mv.relocate(p) for p in pre) | set(NEW_EMPTY_DIRS)
    print("== finishing moves ==")
    do_moves(root, mv)
    missing = [mv.relocate(f) for f in files if not os.path.lexists(os.path.join(root, mv.relocate(f)))]
    print("snapshot files missing after move: %d %s" % (len(missing), missing[:5]))
    print("\n== simulation on the moved tree ==")
    ctx = scan(root, files, Ctx(mv, pre, post), gh, moved=True)
    report(ctx, verbose=False)
    if ctx.issues or missing:
        raise SystemExit("simulation found problems; content has NOT been rewritten yet.")
    print("\n== rewriting ==")
    ctx2 = scan(root, files, Ctx(mv, pre, post), gh, write=True)
    report(ctx2)
    with open(MANIFEST, "w") as fh:
        json.dump(ctx2.expect, fh, ensure_ascii=False)
    print("\n== verifying ==")
    cmd_verify(root)


def cmd_verify(root):
    if not (os.path.exists(SNAPSHOT) and os.path.exists(MANIFEST)):
        raise SystemExit("run apply first")
    with open(SNAPSHOT) as fh:
        snap = json.load(fh)
    files = snap["files"]
    with open(MANIFEST) as fh:
        expect = json.load(fh)
    mv = Mover(files)
    regress, broken_now, known_broken, checked, unknown = [], 0, 0, 0, 0
    left = {k: {u: list(v) for u, v in d.items()} for k, d in expect.items()}
    stale = []
    for p_old in files:
        p_new = mv.relocate(p_old)
        if ext_of(p_old) not in TEXT_EXT or is_skipped(p_old):
            continue
        path = os.path.join(root, p_new)
        if not os.path.isfile(path):
            stale.append(p_new)
            continue
        with open(path, "rb") as fh:
            text = fh.read().decode("utf-8", errors="surrogateescape")
        for s, e, url in iter_link_spans(text):
            low = url.lower()
            if not url or url.startswith("#") or low.startswith(EXTERNAL):
                continue
            core = url.split("#")[0].split("?")[0]
            if not core:
                continue
            dec = unquote(core) if "%" in core else core
            dec = dec.rstrip("/")
            if not dec:
                continue
            if dec.startswith("/"):
                target = os.path.normpath(os.path.join(root, dec[1:]))
            else:
                target = os.path.normpath(os.path.join(os.path.dirname(path), dec))
            valid = os.path.exists(target)
            checked += 1
            rec = (left.get(p_new) or {}).get(url)
            if rec is None:
                unknown += 1
            elif rec[0] > 0:
                rec[0] -= 1
                rec[1] -= 1
                if not valid:
                    regress.append("%s : %s" % (p_new, url))
            else:
                rec[1] -= 1
                if not valid:
                    known_broken += 1
    print("links checked: %d | broken now: %d (known pre-existing %d) | links without expectation record: %d" % (checked, known_broken + len(regress), known_broken, unknown))
    print("files missing after move: %d %s" % (len(stale), stale[:5]))
    print("REGRESSIONS (valid before move, broken now): %d" % len(regress))
    for line in regress[:60]:
        print("  " + line)
    return 1 if regress or stale else 0


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    cmd, root = sys.argv[1], os.path.abspath(sys.argv[2])
    os.chdir(root)
    if cmd == "plan":
        cmd_plan(root, walk_files(root))
    elif cmd == "dry-run":
        files = walk_files(root)
        mv = Mover(files)
        pre = path_set(files)
        post = set(mv.relocate(p) for p in pre) | set(NEW_EMPTY_DIRS)
        ctx = scan(root, files, Ctx(mv, pre, post), github_base(root))
        report(ctx)
        skipped_impact(root, files, ctx)
        print("\nSAMPLES (plain-text rewrites, up to 4 per rule):")
        for rule in sorted(ctx.samples):
            if rule == "links":
                continue
            for line in ctx.samples[rule]:
                print("  [%s] %s" % (rule, line))
        print("\nSAMPLES (rewritten links, first 24):")
        for line in ctx.samples["links"][:24]:
            print("  " + line)
        with open(CHANGED, "w") as fh:
            for p_old, p_new, nl, npl, ext in ctx.changed:
                fh.write("%s\t%s\t%d\t%d\n" % (p_old, p_new, nl, npl))
    elif cmd == "apply":
        cmd_apply(root)
    elif cmd == "resume":
        cmd_resume(root)
    elif cmd == "verify":
        sys.exit(cmd_verify(root))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
