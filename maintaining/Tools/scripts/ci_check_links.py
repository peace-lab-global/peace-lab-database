#!/usr/bin/env python3
"""
CI link checker — baseline mode.

Reads `changed_files.txt` (one relative path per line, produced by the
GitHub Actions workflow) and validates that every relative markdown link
inside those changed files resolves to an existing file. Only NEW broken
links introduced by the changeset cause failure; the repo's ~1000 legacy
broken links (see maintaining/Tools/reports/remediation-backlog-20260622.md) are not
checked here.

Exits 0 if no new broken links, 1 otherwise.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path('.')

EXCLUDE = {
    '.git', '.venv', 'venv', '.env', 'site', 'node_modules', 'logs',
    'reports', 'Tools', 'Project', 'Web', 'Visualization', '规范',
    '.claude', '.codebuddy', '.qoder', '.trae', '__pycache__', '.cache',
}


def build_name_index():
    """filename → list of paths, for bare-name link resolution."""
    index = {}
    for p in ROOT.rglob('*.md'):
        parts = p.relative_to(ROOT).parts
        if any(x in EXCLUDE or x.startswith('.') for x in parts):
            continue
        index.setdefault(p.name, []).append(p)
    return index


def unquote_path(line):
    """git diff --name-only quotes non-ASCII paths (e.g. "02-\\345..."); restore them."""
    if len(line) < 2 or not (line.startswith('"') and line.endswith('"')):
        return line
    body = re.sub(r'\\(?:([0-7]{3})|(.))',
                  lambda m: chr(int(m.group(1), 8)) if m.group(1) else m.group(2),
                  line[1:-1])
    return body.encode('latin-1').decode('utf-8')


def main():
    changed = Path('changed_files.txt')
    if not changed.exists():
        print("No changed_files.txt — nothing to check.")
        return 0
    files = [unquote_path(l.strip()) for l in changed.read_text().splitlines() if l.strip()]
    # imported standalone projects keep their original link graph;
    # their legacy broken links are baselined at import time
    imported_prefixes = (
        'wiki/04-人文艺术/sit-music-database/',
        'wiki/04-人文艺术/aporia-database/',
        'wiki/04-人文艺术/cinelume-database/',
        'wiki/04-人文艺术/panna-arts-database/',
        'wiki/04-人文艺术/better-call-saull-database/',
        # fat-looser-database split import (2026-12)
        'wiki/02-心智心理/减脂与体重管理/',
        'wiki/03-生命科学/减脂与体重管理/',
        'wiki/06-临床专题/减脂与体重管理/',
    )
    files = [f for f in files if not f.startswith(imported_prefixes)]
    if not files:
        print("No changed content files to check.")
        return 0

    index = build_name_index()
    new_broken = 0
    missing = 0

    for rel in files:
        fp = ROOT / rel
        if not fp.exists():
            print(f"  X {rel}: listed as changed but missing on disk")
            missing += 1
            continue
        try:
            text = fp.read_text(encoding='utf-8')
        except Exception:
            continue
        for m in re.finditer(r'(?!!)\[([^\]]*)\]\(([^)]+)\)', text):
            link = m.group(2).split('#')[0].split(' ')[0].strip()
            if link.startswith('<') and link.endswith('>'):
                link = link[1:-1]
            # skip anything with a URI scheme (http:, mailto:, weread:, obsidian:, data: ...)
            if not link or re.match(r'^[A-Za-z][A-Za-z0-9+.\-]*:', link):
                continue
            # URLs may be percent-encoded (e.g. %E5%BF%83...); decode before resolving
            decoded = unquote(link)
            # resolve relative to the file's directory
            if decoded.startswith('/'):
                target = (ROOT / decoded.lstrip('/')).resolve()
            else:
                target = (fp.parent / decoded).resolve()
            if target.exists():
                continue
            # fall back to filename-only resolution (common in this repo)
            name = Path(decoded).name
            if name in index:
                continue
            print(f"  X {rel}: broken link '{link}'")
            new_broken += 1

    if new_broken or missing:
        print(f"\nFAILED: {new_broken} new broken link(s), {missing} missing file(s).")
        return 1
    print(f"OK: checked {len(files)} changed file(s); no new broken links.")
    return 0


if __name__ == '__main__':
    sys.exit(main())
