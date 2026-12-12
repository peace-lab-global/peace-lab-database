#!/usr/bin/env python3
"""Build a read-only chapter inventory for the six-book editorial audit.

The output is descriptive evidence, not a quality score. Run from any directory:
    python3 maintaining/Tools/scripts/audit_six_books.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "book"
OUT = BOOK / "audits"
BOOKS = {
    "bob": "身体之书",
    "boc": "创造之书",
    "bol": "孤独之书",
    "bom": "意义之书",
    "bos": "力量之书",
    "bot": "时间之书",
}
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
SENTENCE = re.compile(r"[^。！？!?；;\n]+[。！？!?；;]?")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
METADATA = [
    "title", "description", "category", "tags", "last_updated",
    "difficulty", "reading_level", "estimated_read_time", "intent_queries",
]


def local_target(raw: str) -> str | None:
    raw = raw.strip().split()[0].strip("<>")
    if not raw or raw.startswith(("#", "http://", "https://", "mailto:", "tel:")):
        return None
    return raw


def resolve(path: Path, raw: str) -> Path:
    target = unquote(raw.split("#", 1)[0])
    return (path.parent / target).resolve()


def github_slug(title: str) -> str:
    title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
    title = re.sub(r"<[^>]+>", "", title)
    title = title.replace("`", "").replace("*", "").replace("_", "_")
    title = re.sub(r"[^\w\- ]", "", title.lower(), flags=re.UNICODE)
    return re.sub(r"\s+", "-", title.strip())


def anchor_set(path: Path) -> set[str]:
    if path.suffix.lower() != ".md" or not path.is_file():
        return set()
    text = path.read_text(encoding="utf-8")
    anchors = set(re.findall(r"<a\s+(?:id|name)=[\"']([^\"']+)[\"']", text, re.IGNORECASE))
    anchors.update(re.findall(r"\{#([^}\s]+)\}", text))
    counts: dict[str, int] = {}
    in_fence = False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING.match(line)
        if not match:
            continue
        base = github_slug(match.group(2))
        count = counts.get(base, 0)
        counts[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")
    return anchors


def table_issues(lines: list[str]) -> tuple[int, int]:
    blocks = 0
    bad_blocks = 0
    index = 0
    while index < len(lines):
        if not (lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2):
            index += 1
            continue
        block = []
        while index < len(lines) and lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2:
            block.append(lines[index])
            index += 1
        blocks += 1
        widths = {len(re.findall(r"(?<!\\)\|", line)) for line in block}
        if len(widths) > 1:
            bad_blocks += 1
    return blocks, bad_blocks


def main() -> None:
    rows: list[dict[str, object]] = []
    anchor_cache: dict[Path, set[str]] = {}
    for code, book_name in BOOKS.items():
        for path in sorted((BOOK / code).glob("Ch*.md")):
            match = re.match(r"Ch(\d{2})_", path.name)
            if not match:
                continue
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()
            frontmatter = {}
            if lines and lines[0].strip() == "---":
                end = lines[1:].index("---") + 1 if "---" in lines[1:] else 0
                if end:
                    for line in lines[1:end]:
                        if ":" in line:
                            key, value = line.split(":", 1)
                            frontmatter[key.strip()] = value.strip()
            headings = []
            in_fence = False
            fences = 0
            fence_languages: dict[str, int] = {}
            table_lines = 0
            ascii_box_lines = 0
            for line in lines:
                if FENCE.match(line):
                    if not in_fence:
                        fences += 1
                        language = FENCE.match(line).group(0).strip("`~") or "none"
                        fence_languages[language] = fence_languages.get(language, 0) + 1
                    in_fence = not in_fence
                    continue
                if in_fence:
                    if re.search(r"[┌┐└┘├┤┬┴┼│]", line):
                        ascii_box_lines += 1
                    continue
                hmatch = HEADING.match(line)
                if hmatch:
                    headings.append((len(hmatch.group(1)), hmatch.group(2)))
                if line.lstrip().startswith("|") and line.count("|") >= 2:
                    table_lines += 1
            levels = [level for level, _ in headings]
            skipped_levels = sum(
                1 for previous, current in zip(levels, levels[1:]) if current > previous + 1
            )
            evidence = sorted({int(n) for n in re.findall(r"〔证(\d+)〕", text)})
            evidence_table = sorted({
                int(n) for n in re.findall(r"^\|\s*〔证(\d+)〕", text, re.MULTILINE)
            })
            links = LINK.findall(text)
            broken = []
            broken_anchors = []
            for raw in links:
                local = local_target(raw)
                if not local:
                    continue
                target = resolve(path, local)
                if not target.exists():
                    broken.append(local)
                    continue
                if "#" in local and target.suffix.lower() == ".md":
                    fragment = unquote(local.split("#", 1)[1])
                    if target not in anchor_cache:
                        anchor_cache[target] = anchor_set(target)
                    if fragment and fragment not in anchor_cache[target]:
                        broken_anchors.append(local)
            cjk_count = len(CJK.findall(text))
            table_blocks, bad_table_blocks = table_issues(lines)
            heading_titles = [re.sub(r"\s+", " ", title).strip().casefold() for _, title in headings]
            duplicate_headings = len(heading_titles) - len(set(heading_titles))
            paragraph_lengths = [
                len(CJK.findall(paragraph))
                for paragraph in re.split(r"\n\s*\n", text)
                if paragraph.strip() and not paragraph.lstrip().startswith(("#", "|", "```", "~~~"))
            ]
            ascii_widths = [len(line) for line in lines if re.search(r"[┌┐└┘├┤┬┴┼│]", line)]
            sentence_lengths = [
                len(CJK.findall(s)) for s in SENTENCE.findall(text) if len(CJK.findall(s)) >= 8
            ]
            long_sentences = sum(length > 80 for length in sentence_lengths)
            stop_patterns = ["停止条件", "停止", "不适用", "先做一件事", "求助", "转介", "分诊"]
            rows.append({
                "book_code": code,
                "book": book_name,
                "chapter": int(match.group(1)),
                "path": str(path.relative_to(ROOT)),
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "revision_state": "已修订" if evidence and evidence_table else "未修订",
                "cjk_chars": cjk_count,
                "lines": len(lines),
                "estimated_minutes": round(cjk_count / 350, 1),
                "metadata_minutes": frontmatter.get("estimated_read_time", ""),
                "missing_metadata": "|".join(k for k in METADATA if k not in frontmatter),
                "h1_count": levels.count(1),
                "h2_count": levels.count(2),
                "h3_count": levels.count(3),
                "heading_level_skips": skipped_levels,
                "table_lines": table_lines,
                "table_blocks": table_blocks,
                "inconsistent_table_blocks": bad_table_blocks,
                "duplicate_headings": duplicate_headings,
                "empty_image_alt_count": len(re.findall(r"!\[\s*\]\(", text)),
                "fenced_blocks": fences,
                "fence_languages": json.dumps(fence_languages, ensure_ascii=False, sort_keys=True),
                "mermaid_blocks": fence_languages.get("mermaid", 0),
                "ascii_box_lines": ascii_box_lines,
                "images": len(re.findall(r"!\[", text)),
                "local_links": sum(local_target(raw) is not None for raw in links),
                "broken_local_links": "|".join(broken),
                "broken_anchor_links": "|".join(broken_anchors),
                "evidence_markers": len(evidence),
                "evidence_missing": "|".join(str(n) for n in evidence if n not in evidence_table),
                "evidence_orphan": "|".join(str(n) for n in evidence_table if n not in evidence),
                "mean_sentence_cjk": round(sum(sentence_lengths) / len(sentence_lengths), 1) if sentence_lengths else 0,
                "max_sentence_cjk": max(sentence_lengths, default=0),
                "max_paragraph_cjk": max(paragraph_lengths, default=0),
                "paragraphs_over_350_cjk": sum(length > 350 for length in paragraph_lengths),
                "max_ascii_diagram_width": max(ascii_widths, default=0),
                "sentences_over_80_cjk": long_sentences,
                "safety_term_hits": sum(text.count(term) for term in stop_patterns),
                "unclosed_fence": in_fence,
            })
    rows.sort(key=lambda row: (list(BOOKS).index(str(row["book_code"])), int(row["chapter"])))
    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "chapter_inventory.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "audit_date": date.today().isoformat(),
        "scope": "six books, Ch01-Ch23; bop excluded as reference baseline",
        "snapshot_sha256": hashlib.sha256("\n".join(
            f"{row['path']}:{row['source_sha256']}" for row in rows
        ).encode("utf-8")).hexdigest(),
        "books": {
            code: {
                "name": name,
                "chapters": len([r for r in rows if r["book_code"] == code]),
                "cjk_chars": sum(int(r["cjk_chars"]) for r in rows if r["book_code"] == code),
                "revised": sum(r["revision_state"] == "已修订" for r in rows if r["book_code"] == code),
                "fenced_blocks": sum(int(r["fenced_blocks"]) for r in rows if r["book_code"] == code),
                "mermaid_blocks": sum(int(r["mermaid_blocks"]) for r in rows if r["book_code"] == code),
                "ascii_box_lines": sum(int(r["ascii_box_lines"]) for r in rows if r["book_code"] == code),
                "table_lines": sum(int(r["table_lines"]) for r in rows if r["book_code"] == code),
                "broken_local_links": sum(bool(r["broken_local_links"]) for r in rows if r["book_code"] == code),
                "broken_anchor_links": sum(bool(r["broken_anchor_links"]) for r in rows if r["book_code"] == code),
                "inconsistent_table_blocks": sum(int(r["inconsistent_table_blocks"]) for r in rows if r["book_code"] == code),
                "duplicate_headings": sum(int(r["duplicate_headings"]) for r in rows if r["book_code"] == code),
                "missing_metadata": sum(bool(r["missing_metadata"]) for r in rows if r["book_code"] == code),
            }
            for code, name in BOOKS.items()
        },
        "total_chapters": len(rows),
        "total_cjk_chars": sum(int(r["cjk_chars"]) for r in rows),
        "chapters_with_broken_links": sum(bool(r["broken_local_links"]) for r in rows),
        "chapters_with_broken_anchors": sum(bool(r["broken_anchor_links"]) for r in rows),
        "inconsistent_table_blocks": sum(int(r["inconsistent_table_blocks"]) for r in rows),
        "duplicate_headings": sum(int(r["duplicate_headings"]) for r in rows),
        "chapters_missing_metadata": sum(bool(r["missing_metadata"]) for r in rows),
        "chapters_with_unclosed_fence": sum(bool(r["unclosed_fence"]) for r in rows),
    }
    (OUT / "coverage.json").write_text(
        json.dumps({"summary": summary, "chapters": rows}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
