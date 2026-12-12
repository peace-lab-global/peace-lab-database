#!/usr/bin/env python3
"""Validate six-book audit coverage, scoring arithmetic and report links."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
AUDITS = ROOT / "book" / "audits"
BOOKS = {
    "bob": "身体之书", "boc": "创造之书", "bol": "孤独之书",
    "bom": "意义之书", "bos": "力量之书", "bot": "时间之书",
}
DIMENSIONS = ["depth", "breadth", "agent", "readability", "usability", "legibility", "diagram"]
WEIGHTS = dict(zip(DIMENSIONS, [4, 3, 3, 2, 3, 2, 3]))
GATES = ["safety", "evidence", "task_contract", "text_equivalent", "optionality"]
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


def grade(total: int) -> str:
    if total >= 90:
        return "A"
    if total >= 80:
        return "B"
    if total >= 70:
        return "C"
    if total >= 60:
        return "D"
    return "F"


def local_link(path: Path, raw: str) -> Path | None:
    raw = raw.strip().split()[0].strip("<>")
    if not raw or raw.startswith(("#", "http://", "https://", "mailto:", "tel:")):
        return None
    return (path.parent / unquote(raw.split("#", 1)[0])).resolve()


def main() -> None:
    errors: list[str] = []
    all_chapters: list[dict] = []
    book_summaries: list[dict] = []
    inventory_path = AUDITS / "chapter_inventory.csv"
    snapshot_hashes: dict[str, str] = {}
    if inventory_path.exists():
        with inventory_path.open(encoding="utf-8-sig", newline="") as handle:
            snapshot_hashes = {row["path"]: row.get("source_sha256", "") for row in csv.DictReader(handle)}
    else:
        errors.append("missing book/audits/chapter_inventory.csv")
    for code, name in BOOKS.items():
        score_path = AUDITS / f"{code}_scores.json"
        report_path = AUDITS / f"{code}_CHAPTER_AUDIT.md"
        if not score_path.exists():
            errors.append(f"missing {score_path.relative_to(ROOT)}")
            continue
        if not report_path.exists():
            errors.append(f"missing {report_path.relative_to(ROOT)}")
            continue
        data = json.loads(score_path.read_text(encoding="utf-8"))
        chapters = data.get("chapters", [])
        report = report_path.read_text(encoding="utf-8")
        numbers = [int(c["chapter"]) for c in chapters]
        if data.get("book_code") != code:
            errors.append(f"{code}: book_code mismatch")
        if data.get("book_name") != name:
            errors.append(f"{code}: book_name mismatch")
        if data.get("reviewed_chapters") != 23 or numbers != list(range(1, 24)):
            errors.append(f"{code}: chapter coverage is {numbers}, expected 1-23")
        chapter_positions = sorted(
            (position, name)
            for other in chapters
            for name in [Path(other["path"]).name]
            if (position := report.find(name)) >= 0
        )
        for raw in LINK.findall(report):
            target = local_link(report_path, raw)
            if target is not None and not target.exists():
                errors.append(f"{code}: broken report link {raw}")
        for chapter in chapters:
            number = int(chapter["chapter"])
            source = ROOT / chapter["path"]
            if not source.is_file():
                errors.append(f"{code} Ch{number:02d}: source missing {chapter['path']}")
            if source.parent.name != code or not source.name.startswith(f"Ch{number:02d}_"):
                errors.append(f"{code} Ch{number:02d}: path does not match chapter")
            if source.name not in report:
                errors.append(f"{code} Ch{number:02d}: report lacks chapter filename")
            start = report.find(source.name)
            end = min((position for position, _ in chapter_positions if position > start), default=len(report))
            section = report[start:end]
            if str(chapter.get("total")) not in section:
                errors.append(f"{code} Ch{number:02d}: report section lacks JSON total")
            if "优先改进" not in section and not re.search(r"^- (?:\*\*)?改进(?:\*\*)?[：:]", section, re.MULTILINE):
                errors.append(f"{code} Ch{number:02d}: report section lacks prioritized improvements")
            scores = chapter.get("scores", {})
            summary_prefix = report[:report.find(source.name)] if source.name in report else report
            table_row = next(
                (line for line in summary_prefix.splitlines() if re.match(rf"^\|\s*{number}\s*\|", line)),
                None,
            )
            if table_row is None:
                errors.append(f"{code} Ch{number:02d}: report summary table row missing")
            else:
                cells = [cell.strip() for cell in table_row.strip().strip("|").split("|")]
                if len(cells) >= 12:
                    expected_scores = [str(chapter.get("scores", {}).get(d)) for d in DIMENSIONS]
                    if cells[2:9] != expected_scores:
                        errors.append(f"{code} Ch{number:02d}: report/JSON score row mismatch")
                    if cells[9] != str(chapter.get("total")) or cells[10] != str(chapter.get("grade")):
                        errors.append(f"{code} Ch{number:02d}: report/JSON total or grade mismatch")
                else:
                    errors.append(f"{code} Ch{number:02d}: unrecognized summary table row")
            for dimension in DIMENSIONS:
                value = scores.get(dimension)
                if not isinstance(value, int) or isinstance(value, bool) or not 0 <= value <= 5:
                    errors.append(f"{code} Ch{number:02d}: invalid {dimension}={value!r}")
            if all(isinstance(scores.get(d), int) for d in DIMENSIONS):
                expected = sum(scores[d] * WEIGHTS[d] for d in DIMENSIONS)
                if chapter.get("total") != expected:
                    errors.append(f"{code} Ch{number:02d}: total {chapter.get('total')} != {expected}")
                if chapter.get("grade") != grade(expected):
                    errors.append(f"{code} Ch{number:02d}: grade mismatch")
            gates = chapter.get("gates", {})
            notes = chapter.get("gate_notes", {})
            if set(gates) != set(GATES):
                errors.append(f"{code} Ch{number:02d}: gate keys mismatch")
            if set(notes) != set(GATES):
                errors.append(f"{code} Ch{number:02d}: gate note keys mismatch")
            for gate in GATES:
                if not isinstance(gates.get(gate), bool):
                    errors.append(f"{code} Ch{number:02d}: {gate} is not boolean")
                if not str(notes.get(gate, "")).strip():
                    errors.append(f"{code} Ch{number:02d}: {gate} note empty")
            for key in ["title", "revision_state", "evidence", "strength", "depth_breadth",
                        "readability_usability_legibility", "diagram_audit", "agent_audit", "improvements"]:
                if not str(chapter.get(key, "")).strip():
                    errors.append(f"{code} Ch{number:02d}: {key} empty")
            improvements = chapter.get("improvements", [])
            if not isinstance(improvements, list) or not 1 <= len(improvements) <= 3:
                errors.append(f"{code} Ch{number:02d}: improvements must have 1-3 items")
            chapter = dict(chapter)
            chapter["book_code"] = code
            chapter["book"] = name
            chapter["source_sha256"] = hashlib.sha256(source.read_bytes()).hexdigest() if source.exists() else ""
            snapshot_hash = snapshot_hashes.get(chapter["path"])
            if snapshot_hash and chapter["source_sha256"] != snapshot_hash:
                errors.append(f"{code} Ch{number:02d}: source changed after inventory snapshot")
            all_chapters.append(chapter)
        if chapters and all(isinstance(c.get("scores", {}).get(d), int) for c in chapters for d in DIMENSIONS):
            dimension_means = {
                d: round(sum(c["scores"][d] for c in chapters) / len(chapters), 2) for d in DIMENSIONS
            }
            book_total_exact = sum(c["total"] for c in chapters) / len(chapters)
            book_total = round(book_total_exact, 1)
            book_summaries.append({
                "book_code": code, "book": name, "chapters": len(chapters),
                **dimension_means, "total": book_total, "total_exact": book_total_exact,
                "grade": grade(round(book_total)),
                "gate_pass_rates": {
                    gate: round(sum(bool(c["gates"][gate]) for c in chapters) / len(chapters) * 100, 1)
                    for gate in GATES
                },
                "A": sum(c["grade"] == "A" for c in chapters),
                "B": sum(c["grade"] == "B" for c in chapters),
                "C": sum(c["grade"] == "C" for c in chapters),
                "D": sum(c["grade"] == "D" for c in chapters),
                "F": sum(c["grade"] == "F" for c in chapters),
            })
    for summary in book_summaries:
        report = (AUDITS / f"{summary['book_code']}_CHAPTER_AUDIT.md").read_text(encoding="utf-8")
        exact = summary["total_exact"]
        if f"{exact:.2f}" not in report and f"{exact:.1f}" not in report:
            errors.append(f"{summary['book_code']}: book-level mean missing from report")
        for dimension in DIMENSIONS:
            mean = summary[dimension]
            if f"{mean:.2f}" not in report and f"{mean:.1f}" not in report:
                errors.append(f"{summary['book_code']}: book-level {dimension} mean missing from report")
        for gate in GATES:
            passed = round(summary["gate_pass_rates"][gate] / 100 * 23)
            if f"{passed}/23" not in report and f"{passed}／23" not in report:
                errors.append(f"{summary['book_code']}: book-level {gate} pass count missing from report")
    book_summaries.sort(key=lambda row: row["total"], reverse=True)
    all_chapters.sort(key=lambda row: (list(BOOKS).index(row["book_code"]), row["chapter"]))
    result = {
        "valid": not errors,
        "errors": errors,
        "expected_chapters": 138,
        "validated_chapters": len(all_chapters),
        "books": book_summaries,
        "chapters": all_chapters,
    }
    (AUDITS / "master_scores.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    summary_fields = ["book_code", "book", "chapters", *DIMENSIONS, "total", "grade",
                      *[f"gate_{g}" for g in GATES], "A", "B", "C", "D", "F"]
    with (AUDITS / "book_summary.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=summary_fields, lineterminator="\n")
        writer.writeheader()
        for row in book_summaries:
            writer.writerow({
                **{key: row[key] for key in summary_fields if key in row},
                **{f"gate_{gate}": row["gate_pass_rates"][gate] for gate in GATES},
            })
    print(json.dumps({
        "valid": result["valid"], "validated_chapters": len(all_chapters),
        "error_count": len(errors), "errors": errors[:30],
        "book_totals": {row["book"]: row["total"] for row in book_summaries},
    }, ensure_ascii=False, indent=2))
    raise SystemExit(0 if not errors else 1)


if __name__ == "__main__":
    main()
