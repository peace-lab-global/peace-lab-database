#!/usr/bin/env python3
"""Normalize E2E selected_path fragments to real Markdown heading anchors."""
from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
AUDITS = ROOT / "book" / "audits"
CODES = ["bob", "boc", "bol", "bom", "bos", "bot"]
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")

spec = importlib.util.spec_from_file_location("audit_inventory", ROOT / "Tools" / "scripts" / "audit_six_books.py")
inventory = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(inventory)


def heading_anchors(path: Path) -> list[tuple[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    counts: dict[str, int] = {}
    result = []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING.match(line)
        if not match:
            continue
        base = inventory.github_slug(match.group(2))
        count = counts.get(base, 0)
        counts[base] = count + 1
        anchor = base if count == 0 else f"{base}-{count}"
        result.append((match.group(2).strip(), anchor))
    return result


def resolve_anchor(path: Path, fragment: str) -> str | None:
    fragment = unquote(fragment)
    anchors = heading_anchors(path)
    valid = {anchor for _, anchor in anchors}
    if fragment in valid:
        return fragment
    key = fragment
    line_number = None
    numbered = re.match(r"^(\d+)-(.*)$", fragment)
    if numbered:
        line_number = int(numbered.group(1))
        key = numbered.group(2)
    lines = path.read_text(encoding="utf-8").splitlines()
    if line_number and 1 <= line_number <= len(lines):
        for index in [line_number - 1, *range(line_number, min(len(lines), line_number + 7)), *range(line_number - 2, max(-1, line_number - 10), -1)]:
            match = HEADING.match(lines[index])
            if match:
                base = inventory.github_slug(match.group(2))
                for title, anchor in anchors:
                    if inventory.github_slug(title) == base:
                        return anchor
    normalized_key = re.sub(r"[^\w\u3400-\u9fff]+", "", key).lower()
    for title, anchor in anchors:
        normalized_title = re.sub(r"[^\w\u3400-\u9fff]+", "", title).lower()
        if normalized_key and (normalized_key in normalized_title or normalized_title in normalized_key):
            return anchor
    return None


def main() -> None:
    total = 0
    unresolved = []
    for code in CODES:
        json_path = AUDITS / f"e2e_{code}.json"
        md_path = AUDITS / f"e2e_{code}.md"
        data = json.loads(json_path.read_text(encoding="utf-8"))
        md = md_path.read_text(encoding="utf-8")
        replacements = {}
        for task in data["tasks"]:
            normalized_paths = []
            for raw in task["selected_path"]:
                if "#" not in raw:
                    normalized_paths.append(raw)
                    continue
                path_text, fragment = raw.split("#", 1)
                path = ROOT / path_text
                if not path.exists():
                    unresolved.append((code, task["task_type"], raw, "missing path"))
                    normalized_paths.append(raw)
                    continue
                anchor = resolve_anchor(path, fragment)
                if anchor is None:
                    unresolved.append((code, task["task_type"], raw, "unresolved anchor"))
                    normalized_paths.append(raw)
                    continue
                new = f"{path_text}#{anchor}"
                normalized_paths.append(new)
                if new != raw:
                    total += 1
                    replacements[raw] = new
            task["selected_path"] = normalized_paths
        for old, new in replacements.items():
            md = md.replace(old, new)
        data["main_review"] = {
            "status": "passed_after_path_normalization" if not any(item[0] == code for item in unresolved) else "needs_review",
            "normalized_selected_paths": len(replacements),
            "note": "主审将行号—标题式伪锚点映射为真实Markdown标题锚点；汇总器须实际验证，不采信执行器自报crosslink_valid。",
        }
        json_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        md_path.write_text(md, encoding="utf-8")
    print(json.dumps({"normalized": total, "unresolved": unresolved}, ensure_ascii=False, indent=2))
    raise SystemExit(1 if unresolved else 0)


if __name__ == "__main__":
    main()
