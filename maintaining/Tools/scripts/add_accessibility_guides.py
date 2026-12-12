#!/usr/bin/env python3
"""Add task-fit table guides and label unlabelled text fences."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "book"
CODES = ["bob", "boc", "bol", "bom", "bos", "bot"]
HEADING = re.compile(r"^##\s+(.+)$")
FENCE = re.compile(r"^\s*(```|~~~)(.*)$")
CAPTION = re.compile(r"^\*\*表\s*(\d+)\s*-\s*(\d+)")


def guide_for(header: str) -> str:
    if "如果" in header:
        return "读法：从第一行开始，遇到符合的一行就执行；停止或转介优先于完成。"
    if "停止" in header or "转介" in header:
        return "读法：先看停止或转介，再选符合当前情形的一行；不符合就跳过。"
    if "先读" in header or "入口" in header:
        return "读法：先找与你当前情形最接近的一行，只选一个入口；不分类、不评分。"
    return "读法：先看每列表头，再只选与当前问题有关的一行；表格用于观察与选择，不作诊断或人格判断。"


def normalize(path: Path) -> tuple[int, int]:
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()
    chapter = int(re.match(r"Ch(\d{2})_", path.name).group(1))
    existing = [int(match.group(2)) for line in lines if (match := CAPTION.match(line.strip())) and int(match.group(1)) == chapter]
    next_number = max(existing, default=0) + 1
    output: list[str] = []
    index = 0
    in_fence = False
    added_tables = 0
    labeled_fences = 0
    while index < len(lines):
        line = lines[index]
        fence = FENCE.match(line)
        if fence:
            if not in_fence and not fence.group(2).strip():
                marker = fence.group(1)
                output.append(f"{marker}text")
                labeled_fences += 1
            else:
                output.append(line)
            in_fence = not in_fence
            index += 1
            continue
        if in_fence:
            output.append(line)
            index += 1
            continue
        if not (line.lstrip().startswith("|") and line.count("|") >= 2):
            output.append(line)
            index += 1
            continue
        block = []
        while index < len(lines) and lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2:
            block.append(lines[index])
            index += 1
        is_evidence = "编号" in block[0] and "可信度" in block[0]
        section_start = max((i for i in range(len(output) - 1, -1, -1) if HEADING.match(output[i])), default=0)
        section_text = "\n".join(output[section_start:])
        has_caption = any(item.strip().startswith("**表") for item in output[section_start:])
        has_read = "读法" in section_text or "表题" in section_text
        if not is_evidence and not has_caption and not has_read:
            heading_match = HEADING.match(output[section_start]) if output else None
            heading = heading_match.group(1).strip() if heading_match else "内容表"
            output.extend([f"**表{chapter}-{next_number} {heading}**", "", guide_for(block[0]), ""])
            next_number += 1
            added_tables += 1
        output.extend(block)
    text = "\n".join(output) + "\n"
    if text != original:
        path.write_text(text, encoding="utf-8")
    return added_tables, labeled_fences


def main() -> None:
    tables = 0
    fences = 0
    changed = []
    for code in CODES:
        for path in sorted((BOOK / code).glob("Ch*.md")):
            if not re.match(r"Ch\d{2}_", path.name):
                continue
            table_count, fence_count = normalize(path)
            if table_count or fence_count:
                changed.append(str(path.relative_to(ROOT)))
            tables += table_count
            fences += fence_count
    print(f"Added guides to {tables} tables; labeled {fences} fences; changed {len(changed)} chapters.")
    for path in changed:
        print(path)


if __name__ == "__main__":
    main()
