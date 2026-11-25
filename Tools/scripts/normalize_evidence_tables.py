#!/usr/bin/env python3
"""Reorder evidence-table rows to match first occurrence in chapter text."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "book"
ROW = re.compile(r"^\|\s*〔证(\d+)〕\s*\|")


def normalize(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    first_seen = list(dict.fromkeys(int(n) for n in re.findall(r"〔证(\d+)〕", original)))
    lines = original.splitlines()
    output: list[str] = []
    index = 0
    changed = False
    while index < len(lines):
        line = lines[index]
        if not (line.lstrip().startswith("|") and "编号" in line and "可信度" in line):
            output.append(line)
            index += 1
            continue
        output.append(line)
        index += 1
        if index < len(lines) and lines[index].lstrip().startswith("|"):
            output.append(lines[index])
            index += 1
        rows: dict[int, str] = {}
        while index < len(lines) and ROW.match(lines[index].strip()):
            match = ROW.match(lines[index].strip())
            rows[int(match.group(1))] = lines[index]
            index += 1
        order = [n for n in first_seen if n in rows] + sorted(n for n in rows if n not in first_seen)
        reordered = [rows[n] for n in order]
        if reordered != [line for line in lines[len(output):index]]:
            changed = True
        output.extend(reordered)
    text = "\n".join(output) + "\n"
    if changed:
        path.write_text(text, encoding="utf-8")
    return changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--book", choices=["bob", "boc", "bol", "bom", "bos", "bot"])
    args = parser.parse_args()
    codes = [args.book] if args.book else ["bob", "boc", "bol", "bom", "bos", "bot"]
    changed = []
    for code in codes:
        for path in sorted((BOOK / code).glob("Ch*.md")):
            if normalize(path):
                changed.append(str(path.relative_to(ROOT)))
    print(f"Reordered evidence tables in {len(changed)} chapter files.")
    for path in changed:
        print(path)


if __name__ == "__main__":
    main()
