#!/usr/bin/env python3
"""Render six-book revision progress from executor manifests."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUDITS = ROOT / "book" / "audits"
BOOKS = {"bob": "身体之书", "boc": "创造之书", "bol": "孤独之书", "bom": "意义之书", "bos": "力量之书", "bot": "时间之书"}


def main() -> None:
    lines = [
        "# 六书全面改进进度",
        "",
        "更新日期：2026-11-24。本页由 `maintaining/Tools/scripts/revision_status.py` 生成。",
        "",
        "| 书 | 已改章数 | P0 | P1 | P2 | 剩余项 | 契约 | 证据 | 链接 | 格式 | 执行清单 |",
        "|---|---:|---|---|---|---|---:|---:|---:|---:|---|",
    ]
    complete = 0
    diff_path = AUDITS / "revision_diff.json"
    diff = json.loads(diff_path.read_text(encoding="utf-8"))["summary"] if diff_path.exists() else {}
    for code, name in BOOKS.items():
        path = AUDITS / f"revision_{code}.json"
        if not path.exists():
            changed = diff.get(code, {}).get("changed", 0)
            status = "执行中" if changed else "待执行"
            lines.append(f"| {name} | {changed}/23 | {status} | {status} | {status} | 执行器未完成 | — | — | — | — | — |")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        chapters = data.get("chapters_modified", [])
        remaining = data.get("remaining", [])
        checks = data.get("checks", {})
        mark = lambda key: "✓" if checks.get(key) else "×"
        editorial_pass = (
            len(chapters) == 23
            and all(checks.get(k) for k in ["contract", "evidence", "links", "format"])
            and data.get("main_review", {}).get("status") == "passed"
        )
        if editorial_pass:
            complete += 1
        p0 = f"{len(data.get('p0', []))} 项" if data.get("p0") else "—"
        p1 = f"{len(data.get('p1', []))} 项" if data.get("p1") else "—"
        p2 = f"{len(data.get('p2', []))} 项" if data.get("p2") else "—"
        lines.append(
            f"| {name} | {len(chapters)}/23 | {p0} | {p1} | {p2} | {len(remaining)} | "
            f"{mark('contract')} | {mark('evidence')} | {mark('links')} | {mark('format')} | "
            f"[revision_{code}.json](revision_{code}.json) |"
        )
    lines += ["", f"主审编辑验收：**{complete}/6 本**。剩余项中的真人、读屏、移动端、智能体端到端与热线拨测属于验证门，不影响编辑改写是否落盘，但不能据此宣称最高标准认证。", ""]
    for code, name in BOOKS.items():
        path = AUDITS / f"revision_{code}.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        lines += [f"## {name}", ""]
        for key, label in [("p0", "P0"), ("p1", "P1"), ("p2", "P2"), ("remaining", "剩余")]:
            lines.append(f"- {label}：")
            items = data.get(key, [])
            if items:
                lines.extend(f"  - {item}" for item in items)
            else:
                lines.append("  - 无")
        lines.append("")
    (AUDITS / "REVISION_STATUS.md").write_text("\n".join(lines), encoding="utf-8")
    print(AUDITS / "REVISION_STATUS.md")


if __name__ == "__main__":
    main()
