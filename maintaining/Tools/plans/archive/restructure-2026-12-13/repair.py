#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Repair links whose URL got an extra top-level segment inserted by the plain pass.

    python3 repair.py <repo>
"""

import os
import sys
from collections import Counter
from urllib.parse import quote, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
spec = importlib.util.spec_from_file_location("rs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "restructure.py"))
rs = importlib.util.module_from_spec(spec)
sys.argv = ["restructure.py", "none", "/tmp"]
spec.loader.exec_module(rs)
NEWTOPS = ("wiki", "industry", "research", "skills", "career", "reference", "maintaining", "app")
EXCLUDE_PREFIXES = ["book/audits/deepening_2026-12-01/source_archive/"]


def excluded(p):
    return any(p.startswith(x) for x in EXCLUDE_PREFIXES)


def try_repair(p, dec):
    segs = dec.split("/")
    i = 0
    while i < len(segs) and segs[i] in ("..", "."):
        i += 1
    if i >= len(segs) or segs[i] not in NEWTOPS:
        return None
    cand = "/".join(segs[:i] + segs[i + 1:])
    if not cand:
        return None
    if cand.startswith("/"):
        tgt = os.path.normpath(os.path.join(ROOT, cand[1:]))
    else:
        tgt = os.path.normpath(os.path.join(ROOT, os.path.dirname(p), cand))
    return cand if os.path.exists(tgt) else None


def main():
    files = rs.walk_files(ROOT)
    repaired = unrepaired = scanned = 0
    per_rule = Counter()
    left_broken = []
    for p in files:
        if rs.ext_of(p) not in rs.TEXT_EXT or rs.is_skipped(p) or excluded(p):
            continue
        path = os.path.join(ROOT, p)
        try:
            with open(path, "rb") as fh:
                data = fh.read()
        except OSError:
            continue
        text = data.decode("utf-8", errors="surrogateescape")
        spans = []
        for s, e, url in rs.iter_link_spans(text):
            low = url.lower()
            if not url or url.startswith("#") or low.startswith(rs.EXTERNAL):
                continue
            m = None
            import re as _re
            m = _re.search(r"[#?]", url)
            core, rest = (url[: m.start()], url[m.start():]) if m else (url, "")
            if not core:
                continue
            had_pct = "%" in core
            dec = unquote(core) if had_pct else core
            dec = dec.rstrip("/")
            if not dec:
                continue
            tgt = os.path.normpath(os.path.join(ROOT, dec[1:])) if dec.startswith("/") else os.path.normpath(os.path.join(ROOT, os.path.dirname(p), dec))
            scanned += 1
            if os.path.exists(tgt):
                continue
            cand = try_repair(p, dec)
            if cand is None:
                unrepaired += 1
                if len(left_broken) < 80:
                    left_broken.append("%s : %s" % (p, url))
                continue
            new_url = (quote(cand, safe="/-._~!&'()*+,;=:@") if had_pct else cand) + rest
            spans.append((s, e, new_url))
            repaired += 1
            seg = dec.split("/")
            i = 0
            while seg[i] in ("..", "."):
                i += 1
            per_rule[seg[i]] += 1
        if spans:
            out, pos = [], 0
            for s, e, new in spans:
                out.append(text[pos:s]); out.append(new); pos = e
            out.append(text[pos:])
            new_text = "".join(out)
            with open(path, "rb") as fh:
                if fh.read() != data:
                    print("CONCURRENT CHANGE, skipped:", p)
                    continue
            tmp = path + ".repair-tmp"
            with open(tmp, "wb") as fh:
                fh.write(new_text.encode("utf-8", errors="surrogateescape"))
            os.replace(tmp, path)
    print("links scanned: %d | repaired: %d %s | still broken: %d" % (scanned, repaired, dict(per_rule), unrepaired))
    print("\nremaining broken links (first 80, live files only):")
    for line in left_broken:
        print("  " + line)


if __name__ == "__main__":
    main()
