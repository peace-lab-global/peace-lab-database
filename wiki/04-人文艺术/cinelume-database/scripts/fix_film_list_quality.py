#!/usr/bin/env python3
"""
Fix common quality issues in 11-片单/*.md cards.

Targets:
- Remove self-references in "相关推荐".
- Remove/merge duplicate "注意细节" headings.
- Rename generic "主题与孤独感分析" to "主题分析" (content preserved for manual review).
- Fix malformed section headings (empty ## followed by ###).
- Report changes.
"""
import re
import argparse
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
FILM_LIST_DIR = ROOT / "11-片单"


def extract_title(line: str) -> str:
    m = re.search(r"《([^》]+)》", line)
    return m.group(1) if m else ""


def extract_english_title(line: str) -> str:
    m = re.search(r"\*([^*]+)\*", line)
    return m.group(1).strip() if m else ""


def fix_card(text: str):
    original = text
    changes = []

    lines = text.splitlines()
    title = ""
    english_title = ""
    for line in lines:
        if line.startswith("# 《"):
            title = extract_title(line)
            english_title = extract_english_title(line)
            break

    # Fix 1: Rename generic loneliness heading
    if "主题与孤独感分析" in text:
        text = text.replace("主题与孤独感分析", "主题分析")
        changes.append("renamed 主题与孤独感分析 -> 主题分析")

    # Fix 2: Remove duplicate "### 注意细节" blocks (keep first, remove subsequent until next ### or ##)
    new_lines = []
    in_notice = False
    notice_count = 0
    for line in lines:
        if line.strip() == "### 注意细节":
            notice_count += 1
            if notice_count == 1:
                in_notice = True
                new_lines.append(line)
            else:
                in_notice = False  # skip this duplicate heading
            continue
        if in_notice and (line.startswith("## ") or line.startswith("### ")):
            in_notice = False
        if notice_count > 1 and not in_notice and line.strip() == "### 注意细节":
            continue
        if notice_count <= 1 or in_notice:
            new_lines.append(line)

    if notice_count > 1:
        text = "\n".join(new_lines)
        changes.append(f"merged {notice_count} duplicate 注意细节 sections")

    # Fix 3: Remove empty ## heading immediately followed by ###
    text = re.sub(r"\n##\s*\n(###\s+)", r"\n\1", text)
    if "\n##\n" in original and "\n##\n" not in text:
        changes.append("removed empty ## heading")

    # Fix 4: Remove self-references in 相关推荐
    if title and "## 相关推荐" in text:
        def remove_self_ref(match):
            header = match.group(1)
            block = match.group(2)
            cleaned = []
            removed = False
            for line in block.splitlines():
                stripped = line.strip("- *• ")
                if stripped == title or stripped == english_title:
                    removed = True
                    continue
                cleaned.append(line)
            if removed:
                changes.append("removed self-reference in 相关推荐")
            return header + "\n".join(cleaned)

        text = re.sub(
            r"(## 相关推荐\n\n)(.*?)(?=\n## |\n---|\Z)",
            remove_self_ref,
            text,
            flags=re.DOTALL,
        )

    return text, changes


def main():
    parser = argparse.ArgumentParser(description="Fix film-list card quality issues")
    parser.add_argument("--write", action="store_true", help="Apply fixes to files")
    parser.add_argument("--verbose", action="store_true", help="Print per-file changes")
    args = parser.parse_args()

    md_files = sorted(FILM_LIST_DIR.glob("*.md"))
    changed_files = []
    all_changes = Counter()

    for path in md_files:
        text = path.read_text(encoding="utf-8")
        new_text, changes = fix_card(text)
        if new_text != text:
            changed_files.append(path.name)
            for c in changes:
                all_changes[c] += 1
            if args.write:
                path.write_text(new_text, encoding="utf-8")
            if args.verbose:
                status = "FIXED" if args.write else "WOULD FIX"
                print(f"[{status}] {path.name}: {', '.join(changes)}")

    print(f"\nTotal files scanned: {len(md_files)}")
    print(f"Files needing fixes: {len(changed_files)}")
    print("\nChange types:")
    for change, count in all_changes.most_common():
        print(f"  - {change}: {count} files")

    if not args.write:
        print("\nRun with --write to apply changes.")


if __name__ == "__main__":
    main()
