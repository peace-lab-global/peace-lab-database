#!/usr/bin/env python3
"""Normalize the eleven task-contract labels to the shared Markdown format."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "book"
LABELS = ["意图", "适合", "不适合", "输入", "步骤", "产出", "完成检查", "停止", "转介", "来源", "术语与依赖"]
PATTERN = re.compile(r"^(?:-\s*)?\*\*(" + "|".join(LABELS) + r")(?:\*\*[：:]?|[：:]\*\*)\s*")


def normalize(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    if "## 使用本章" not in original:
        return False
    before, rest = original.split("## 使用本章", 1)
    contract, after = rest.split("\n## ", 1)
    lines = []
    for line in contract.splitlines():
        match = PATTERN.match(line)
        if match:
            content = line[match.end():].strip()
            lines.append(f"- **{match.group(1)}**：{content}")
        else:
            lines.append(line)
    text = before + "## 使用本章" + "\n".join(lines) + "\n\n## " + after
    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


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
    print(f"Normalized task-contract labels in {len(changed)} chapter files.")
    for path in changed:
        print(path)


if __name__ == "__main__":
    main()
