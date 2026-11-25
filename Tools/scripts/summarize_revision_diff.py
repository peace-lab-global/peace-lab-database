#!/usr/bin/env python3
"""Compare current chapter hashes with the archived pre-revision audit baseline."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUDITS = ROOT / "book" / "audits"
BASELINE = AUDITS / "baseline_2026-11-24" / "coverage.json"
BOOKS = {"bob": "身体之书", "boc": "创造之书", "bol": "孤独之书", "bom": "意义之书", "bos": "力量之书", "bot": "时间之书"}


def main() -> None:
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))["chapters"]
    rows = []
    for old in baseline:
        path = ROOT / old["path"]
        current_hash = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        rows.append({
            "book_code": old["book_code"], "book": old["book"], "chapter": old["chapter"],
            "path": old["path"], "changed": current_hash != old["source_sha256"],
            "baseline_sha256": old["source_sha256"], "current_sha256": current_hash,
            "baseline_cjk_chars": old["cjk_chars"], "current_cjk_chars": len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff]", text)),
            "has_task_contract": "## 使用本章" in text,
            "evidence_markers": len(set(re.findall(r"〔证(\d+)〕", text))),
        })
    summary = {
        code: {
            "book": name,
            "changed": sum(r["changed"] for r in rows if r["book_code"] == code),
            "unchanged": sum(not r["changed"] for r in rows if r["book_code"] == code),
            "with_contract": sum(r["has_task_contract"] for r in rows if r["book_code"] == code),
        }
        for code, name in BOOKS.items()
    }
    (AUDITS / "revision_diff.json").write_text(
        json.dumps({"summary": summary, "chapters": rows}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    with (AUDITS / "revision_diff.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
