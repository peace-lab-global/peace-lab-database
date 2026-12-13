#!/usr/bin/env python3
"""
CI metadata linter.

Reads `changed_files.txt` (one relative path per line) and validates the
YAML frontmatter of each changed content file:
  - frontmatter is present and properly fenced
  - no control characters (catches mojibake / encoding corruption)
  - parseable by PyYAML as a mapping
  - has a non-empty `title` field

Only changed files are linted, so legacy issues elsewhere don't gate CI.
Exits 0 if all checks pass, 1 otherwise.
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path('.')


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
        print("No changed_files.txt — nothing to lint.")
        return 0
    files = [unquote_path(l.strip()) for l in changed.read_text().splitlines() if l.strip()]
    # imported standalone projects keep their own frontmatter conventions
    imported_prefixes = (
        'wiki/04-人文艺术/lonely-reader-database/',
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
    # only lint content files: wiki/industry/research pillars plus skills/ and career/ (extracted from pillars)
    files = [f for f in files if re.match(r'^(wiki/0[1-6]|industry/07|research/08|skills/0[1-8]|career/0[1-8])-', f)]
    if not files:
        print("No changed content files to lint.")
        return 0

    errors = 0
    for rel in files:
        fp = ROOT / rel
        if not fp.exists():
            print(f"  X {rel}: listed as changed but missing on disk")
            errors += 1
            continue
        try:
            text = fp.read_text(encoding='utf-8')
        except Exception as e:
            print(f"  X {rel}: unreadable ({e})")
            errors += 1
            continue
        if not text.startswith('---'):
            continue  # no frontmatter is allowed (e.g. some INDEX files)
        m = re.search(r'\n---\s*\n', text[3:])
        if not m:
            print(f"  X {rel}: unterminated frontmatter")
            errors += 1
            continue
        fm = text[3:3 + m.start()]
        # reject control chars (mojibake / encoding corruption)
        if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', fm):
            print(f"  X {rel}: control characters in frontmatter (encoding corruption)")
            errors += 1
            continue
        try:
            data = yaml.safe_load(fm)
        except yaml.YAMLError as e:
            print(f"  X {rel}: invalid YAML ({str(e)[:60]})")
            errors += 1
            continue
        if not isinstance(data, dict):
            print(f"  X {rel}: frontmatter is not a mapping")
            errors += 1
            continue
        if not data.get('title'):
            print(f"  X {rel}: missing required 'title' field")
            errors += 1
            continue

    if errors:
        print(f"\nFAILED: {errors} metadata error(s) in changed files.")
        return 1
    print(f"OK: linted {len(files)} changed file(s); metadata valid.")
    return 0


if __name__ == '__main__':
    sys.exit(main())
