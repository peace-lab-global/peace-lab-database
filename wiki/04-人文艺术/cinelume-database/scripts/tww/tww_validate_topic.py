#!/usr/bin/env python3
"""
Validate a TV topic directory for structural consistency and metadata.

Usage:
  python3 scripts/tww_validate_topic.py the-newsroom
  python3 scripts/tww_validate_topic.py house-of-cards
  python3 scripts/tww_validate_topic.py veep
"""

import json
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent  # 仓库根目录（本脚本位于 scripts/tww/）
DATA_DIR = BASE_DIR / "scripts" / "data"
TOPICS_DIR = BASE_DIR / "14-专题"

EXPECTED_TOP_FILES = [
    "README.md",
    "从这里开始.md",
    "00-剧集总览.md",
    "01-导演视觉语法.md",
    "03-表演与演绎.md",
    "04-政治哲学.md",
    "05-季节弧线.md",
    "06-必看集数.md",
    "07-人物研究.md",
    "08-形式与修辞.md",
    "09-对比白宫风云.md",
    "10-文化影响与遗产.md",
    "11-制作历史.md",
    "12-口碑与奖项.md",
    "13-教学观影指南.md",
    "14-研究书目.md",
    "15-视觉笔记.md",
    "16-B站发布包.md",
]

# 02 file can be either Sorkin-specific or general writing style
OPTIONAL_TOP_FILES = ["02-索金对白体系.md", "02-写作风格.md"]


def load_expected(show_key: str) -> list[dict]:
    path = DATA_DIR / f"{show_key.replace('-', '_')}_episodes.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate_topic(show_key: str) -> list[str]:
    issues = []
    topic_dir = TOPICS_DIR / show_key
    if not topic_dir.exists():
        return [f"Topic directory not found: {topic_dir}"]

    expected = load_expected(show_key)

    # Check top-level files
    for fname in EXPECTED_TOP_FILES:
        if not (topic_dir / fname).exists():
            issues.append(f"Missing top-level file: {fname}")
    # At least one of the optional 02 files must exist
    if not any((topic_dir / fname).exists() for fname in OPTIONAL_TOP_FILES):
        issues.append("Missing optional top-level file: 02-索金对白体系.md or 02-写作风格.md")

    # Check season reviews
    by_season = {}
    for ep in expected:
        by_season.setdefault(ep["season"], []).append(ep)

    for season, eps in by_season.items():
        season_dir = topic_dir / "季评" / f"第{season:02d}季"
        if not season_dir.exists():
            issues.append(f"Missing season directory: season-{season:02d}")
            continue
        if not (season_dir / "README.md").exists():
            issues.append(f"Missing season README: season-{season:02d}/README.md")

        for ep in eps:
            prefix = f"s{season:02d}e{ep['episode']:02d}-"
            matches = list(season_dir.glob(prefix + "*.md"))
            if not matches:
                issues.append(f"Missing episode file: 第{season:02d}季/{prefix}*.md")
                continue
            fpath = matches[0]
            content = fpath.read_text(encoding="utf-8")
            # Check H1
            h1_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            if not h1_match:
                issues.append(f"No H1 in {fpath.relative_to(topic_dir)}")
            else:
                h1 = h1_match.group(1)
                expected_h1 = f"S{season:02d}E{ep['episode']:02d} · {title}"
                if h1 != expected_h1:
                    issues.append(f"H1 mismatch in {fpath.relative_to(topic_dir)}: got '{h1}', expected '{expected_h1}'")
            # Check metadata line
            if ep.get("written_by") and ep.get("directed_by") and ep.get("air_date"):
                meta_pattern = rf"\*\*编剧\*\*：.*{re.escape(ep['written_by'][:20])}.*\*\*导演\*\*：.*{re.escape(ep['directed_by'][:20])}"
                if not re.search(meta_pattern, content):
                    issues.append(f"Metadata line missing or incomplete in {fpath.relative_to(topic_dir)}")

    # Check internal links
    all_files = {p.relative_to(BASE_DIR).with_suffix("").as_posix() for p in BASE_DIR.rglob("*.md")}
    link_pattern = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
    for md in topic_dir.rglob("*.md"):
        content = md.read_text(encoding="utf-8")
        for m in link_pattern.finditer(content):
            target = m.group(1).strip()
            if target not in all_files:
                issues.append(f"Broken link in {md.relative_to(topic_dir)}: [[{target}]]")

    return issues


def main():
    if len(sys.argv) > 1:
        show_keys = sys.argv[1:]
    else:
        show_keys = ["the-newsroom", "house-of-cards", "veep"]

    all_ok = True
    for show_key in show_keys:
        print(f"\nValidating {show_key}...")
        issues = validate_topic(show_key)
        if issues:
            all_ok = False
            print(f"  {len(issues)} issue(s):")
            for issue in issues[:30]:
                print(f"    - {issue}")
            if len(issues) > 30:
                print(f"    ... and {len(issues) - 30} more")
        else:
            print("  OK")

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
