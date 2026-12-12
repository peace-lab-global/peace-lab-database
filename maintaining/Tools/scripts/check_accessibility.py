#!/usr/bin/env python3
"""Static accessibility and narrow-screen audit for the six books."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "book"
AUDITS = BOOK / "audits"
CODES = ["bob", "boc", "bol", "bom", "bos", "bot"]
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)(.*)$")
DELIMITER = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
GENERIC_LINK = re.compile(r"\[(这里|点击这里|更多|this|here)\]\(([^)]+)\)", re.IGNORECASE)
COLOR_ONLY = re.compile(r"(仅|只|完全)?靠颜色|红色.{0,8}绿色|绿色.{0,8}红色")


def table_blocks(lines: list[str]) -> list[tuple[int, list[str]]]:
    blocks = []
    index = 0
    while index < len(lines):
        if not (lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2):
            index += 1
            continue
        start = index
        block = []
        while index < len(lines) and lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2:
            block.append(lines[index])
            index += 1
        blocks.append((start, block))
    return blocks


def main() -> None:
    errors: list[str] = []
    warnings: list[str] = []
    rows = []
    for code in CODES:
        for path in sorted((BOOK / code).glob("Ch*.md")):
            if not re.match(r"Ch\d{2}_", path.name):
                continue
            rel = str(path.relative_to(ROOT))
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()
            levels = []
            in_fence = False
            fence_language_missing = 0
            ascii_box_lines = 0
            for line in lines:
                fence = FENCE.match(line)
                if fence:
                    if not in_fence and not fence.group(2).strip():
                        fence_language_missing += 1
                    in_fence = not in_fence
                    continue
                if in_fence:
                    if re.search(r"[┌┐└┘├┤┬┴┼│]", line):
                        ascii_box_lines += 1
                    continue
                heading = HEADING.match(line)
                if heading:
                    levels.append(len(heading.group(1)))
            if levels.count(1) != 1:
                errors.append(f"{rel}: H1 count {levels.count(1)}")
            if any(current > previous + 1 for previous, current in zip(levels, levels[1:])):
                errors.append(f"{rel}: heading level skip")
            if in_fence:
                errors.append(f"{rel}: unclosed fence")
            images = IMAGE.findall(text)
            empty_alt = [url for alt, url in images if not alt.strip()]
            if empty_alt:
                errors.append(f"{rel}: {len(empty_alt)} images with empty alt")
            generic_links = GENERIC_LINK.findall(text)
            if generic_links:
                warnings.append(f"{rel}: {len(generic_links)} generic link labels")
            if COLOR_ONLY.search(text):
                warnings.append(f"{rel}: possible color-dependent wording")
            if ascii_box_lines:
                warnings.append(f"{rel}: {ascii_box_lines} ASCII box lines may wrap on narrow screens")
            if fence_language_missing:
                warnings.append(f"{rel}: {fence_language_missing} unlabeled fenced blocks")
            wide_without_text = 0
            table_without_guide = 0
            for start, block in table_blocks(lines):
                widths = {len(re.findall(r"(?<!\\)\|", line)) for line in block}
                width = max(widths) - 1 if widths else 0
                previous = "\n".join(lines[max(0, start - 8):start])
                section_start = max((index for index in range(start) if HEADING.match(lines[index]) and len(HEADING.match(lines[index]).group(1)) == 2), default=0)
                section_text = "\n".join(lines[section_start:start])
                if width >= 4 and "窄屏" not in text:
                    wide_without_text += 1
                is_evidence = bool(block and "编号" in block[0] and "可信度" in block[0])
                if not is_evidence and "读法" not in previous and "读法" not in section_text and "表题" not in section_text and not any(line.strip().startswith("**表") for line in lines[section_start:start]):
                    table_without_guide += 1
            if wide_without_text:
                warnings.append(f"{rel}: {wide_without_text} wide tables without chapter-level narrow-screen text")
            if table_without_guide:
                warnings.append(f"{rel}: {table_without_guide} tables without nearby title or reading guide")
            rows.append({
                "path": rel, "book_code": code,
                "h1_count": levels.count(1), "heading_skips": sum(current > previous + 1 for previous, current in zip(levels, levels[1:])),
                "images": len(images), "empty_alt": len(empty_alt),
                "unlabeled_fences": fence_language_missing, "ascii_box_lines": ascii_box_lines,
                "wide_tables_without_narrow_text": wide_without_text,
                "tables_without_guide": table_without_guide,
                "generic_links": len(generic_links),
            })
    result = {"valid": not errors, "chapters": len(rows), "errors": errors, "warnings": warnings, "rows": rows}
    (AUDITS / "accessibility_report.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (AUDITS / "accessibility_summary.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({
        "valid": result["valid"], "chapters": len(rows), "error_count": len(errors),
        "warning_count": len(warnings), "errors": errors[:30], "warnings": warnings[:30],
        "totals": {key: sum(int(row[key]) for row in rows) for key in ["images", "empty_alt", "unlabeled_fences", "ascii_box_lines", "wide_tables_without_narrow_text", "tables_without_guide", "generic_links"]},
    }, ensure_ascii=False, indent=2))
    raise SystemExit(0 if not errors else 1)


if __name__ == "__main__":
    main()
