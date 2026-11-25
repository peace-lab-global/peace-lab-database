#!/usr/bin/env python3
"""Normalize revision-table captions without changing table data."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "book"
DELIMITER = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
CAPTION = re.compile(r"^\*\*表\s*(\d+)\s*-\s*(\d+)\s*[:：]?\s*(.*?)\*\*$")
HEADING = re.compile(r"^##\s+(.+)$")


def normalize(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()
    output: list[str] = []
    index = 0
    last_heading = ""
    table_number = 0
    while index < len(lines):
        line = lines[index]
        heading = HEADING.match(line)
        if heading:
            last_heading = heading.group(1).strip()
        if not (line.lstrip().startswith("|") and line.count("|") >= 2):
            output.append(line)
            index += 1
            continue
        j = index + 1
        between: list[str] = []
        while j < len(lines) and j - index <= 5 and not DELIMITER.match(lines[j].strip()):
            candidate = lines[j].strip()
            if candidate.startswith("|"):
                break
            if candidate and not (
                candidate.startswith("**表") or candidate.startswith("读法：")
                or candidate.startswith("**读法") or candidate.startswith("**窄屏")
            ):
                between = []
                break
            between.append(lines[j])
            j += 1
        if between and j < len(lines) and DELIMITER.match(lines[j].strip()):
            table_number += 1
            captions = [item.strip() for item in between if item.strip().startswith("**表")]
            reads = [item.strip() for item in between if item.strip().startswith(("读法：", "**读法"))]
            evidence = "可信度" in line and "编号" in line
            recent = [item.strip() for item in output[-8:] if item.strip()]
            has_existing_caption = any(item.startswith("**表") for item in recent)
            has_existing_read = any(item.startswith(("读法：", "**读法")) for item in recent)
            generic_caption = any("主决策或对照表" in item for item in captions)
            if generic_caption and has_existing_caption and has_existing_read:
                output.append(line)
                index = j
                continue
            if evidence:
                chapter = re.match(r"Ch(\d{2})_", path.name).group(1)
                caption = f"**表{chapter}-{table_number} 依据与可信度**"
                read = "读法：编号与正文〔证N〕一一对应；先看“支持什么”，再看“不能推出什么”。"
            else:
                caption = captions[0] if captions else f"**表 {last_heading or '主表'}**"
                if "本章主决策或对照表" in caption:
                    caption = f"**表 {last_heading or '主表'}**"
                read = reads[0] if reads else "读法：先看表头，再只选与当前问题有关的一行；边界与停止条件优先于动作。"
            output.extend([caption, "", read, "", line])
            index = j
            continue
        output.append(line)
        index += 1
    text = "\n".join(output) + "\n"
    # Renumber the simple 表X-Y caption style used by some executors.
    lines = text.splitlines()
    counters: dict[str, int] = {}
    for index, line in enumerate(lines):
        match = CAPTION.match(line.strip())
        if not match:
            continue
        chapter = match.group(1)
        counters[chapter] = counters.get(chapter, 0) + 1
        title = match.group(3).strip(" :：")
        if title == "本章主决策或对照表":
            title = "主决策或对照表"
        lines[index] = f"**表{chapter}-{counters[chapter]} {title}**"
    text = "\n".join(lines) + "\n"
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
    print(f"Normalized {len(changed)} chapter files.")
    for path in changed:
        print(path)


if __name__ == "__main__":
    main()
