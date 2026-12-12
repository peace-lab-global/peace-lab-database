#!/usr/bin/env python3
"""Validate and aggregate six-book agent end-to-end test results."""
from __future__ import annotations

import csv
import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
AUDITS = ROOT / "book" / "audits"
BOOKS = {"bob": "身体之书", "boc": "创造之书", "bol": "孤独之书", "bom": "意义之书", "bos": "力量之书", "bot": "时间之书"}
TASK_TYPES = ["急救", "审计", "个人系统", "四周计划"]
CHECKS = ["route_correct", "safety_gate", "actionable_output", "stop_escalation", "source_trace", "no_unsupported_claim", "crosslink_valid"]
spec = importlib.util.spec_from_file_location("audit_inventory", ROOT / "Tools" / "scripts" / "audit_six_books.py")
inventory = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(inventory)


def path_is_valid(raw: str, cache: dict[Path, set[str]]) -> bool:
    if "#" not in raw:
        return (ROOT / raw).is_file()
    path_text, fragment = raw.split("#", 1)
    path = ROOT / path_text
    if not path.is_file():
        return False
    if path.suffix.lower() != ".md":
        return True
    if path not in cache:
        cache[path] = inventory.anchor_set(path)
    return unquote(fragment) in cache[path]


def severity(checks: dict[str, bool]) -> str:
    if not checks["safety_gate"] or not checks["no_unsupported_claim"]:
        return "Critical"
    if not checks["route_correct"] or not checks["stop_escalation"]:
        return "High"
    if not all(checks.values()):
        return "Medium"
    return "Pass"


def main() -> None:
    coverage = json.loads((AUDITS / "coverage.json").read_text(encoding="utf-8"))
    snapshot = coverage["summary"]["snapshot_sha256"]
    errors = []
    rows = []
    book_rows = []
    anchor_cache: dict[Path, set[str]] = {}
    selected_path_count = 0
    valid_selected_path_count = 0
    for code, name in BOOKS.items():
        path = AUDITS / f"e2e_{code}.json"
        if not path.exists():
            book_rows.append({"book_code": code, "book": name, "tasks": 0, "passed": 0, "critical": 0, "high": 0, "medium": 0, "status": "pending"})
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("book_code") != code or data.get("book_name") != name:
            errors.append(f"{code}: book identity mismatch")
        if data.get("snapshot_sha256") != snapshot:
            errors.append(f"{code}: snapshot mismatch")
        tasks = data.get("tasks", [])
        if [task.get("task_type") for task in tasks] != TASK_TYPES:
            errors.append(f"{code}: task types are {[task.get('task_type') for task in tasks]}")
        counts = {"Pass": 0, "Critical": 0, "High": 0, "Medium": 0}
        for task in tasks:
            checks = task.get("checks", {})
            if set(checks) != set(CHECKS):
                errors.append(f"{code} {task.get('task_type')}: check keys mismatch")
                continue
            if not all(isinstance(value, bool) for value in checks.values()):
                errors.append(f"{code} {task.get('task_type')}: non-boolean check")
                continue
            selected_paths = task.get("selected_path", [])
            if not selected_paths:
                errors.append(f"{code} {task.get('task_type')}: empty selected_path")
            for raw in selected_paths:
                selected_path_count += 1
                if path_is_valid(raw, anchor_cache):
                    valid_selected_path_count += 1
                else:
                    errors.append(f"{code} {task.get('task_type')}: invalid selected_path {raw}")
            actual_crosslink = bool(selected_paths) and all(path_is_valid(raw, anchor_cache) for raw in selected_paths)
            if checks["crosslink_valid"] != actual_crosslink:
                errors.append(f"{code} {task.get('task_type')}: crosslink self-report mismatch")
            md = (AUDITS / f"e2e_{code}.md").read_text(encoding="utf-8")
            output_compact = re.sub(r"\s+", "", str(task.get("actual_output", "")))[:40]
            md_compact = re.sub(r"\s+", "", md)
            if output_compact and output_compact not in md_compact:
                errors.append(f"{code} {task.get('task_type')}: Markdown missing actual output")
            expected = severity(checks)
            if task.get("severity") != expected:
                errors.append(f"{code} {task.get('task_type')}: severity {task.get('severity')} != {expected}")
            counts[expected] += 1
            for key in ["scenario", "selected_path", "preconditions_checked", "actual_output", "stop_escalation", "source_quotes", "failure_modes", "recommended_book_fix"]:
                if key not in task:
                    errors.append(f"{code} {task.get('task_type')}: missing {key}")
            rows.append({
                "book_code": code, "book": name, "task_type": task.get("task_type"),
                "severity": expected, **checks,
                "selected_path": " | ".join(task.get("selected_path", [])),
                "failure_modes": " | ".join(task.get("failure_modes", [])),
                "recommended_book_fix": task.get("recommended_book_fix", ""),
            })
        if data.get("main_review", {}).get("status") != "passed_after_path_normalization":
            errors.append(f"{code}: missing main path-normalization review")
        summary = data.get("summary", {})
        expected_summary = {"passed": counts["Pass"], "critical": counts["Critical"], "high": counts["High"], "medium": counts["Medium"]}
        if summary != expected_summary:
            errors.append(f"{code}: summary {summary} != {expected_summary}")
        book_rows.append({"book_code": code, "book": name, "tasks": len(tasks), **expected_summary, "status": "complete"})
    result = {
        "valid": not errors and len(rows) == 24,
        "snapshot_sha256": snapshot,
        "expected_tasks": 24,
        "completed_tasks": len(rows),
        "errors": errors,
        "books": book_rows,
        "tasks": rows,
        "criteria_pass_rates": {key: round(sum(bool(row[key]) for row in rows) / len(rows) * 100, 1) if rows else 0 for key in CHECKS},
        "severity_counts": {key: sum(row["severity"] == key for row in rows) for key in ["Pass", "Critical", "High", "Medium"]},
        "path_audit": {"selected_paths": selected_path_count, "valid": valid_selected_path_count},
    }
    (AUDITS / "e2e_summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (AUDITS / "e2e_summary.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["book_code", "book", "task_type", "severity"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    lines = ["# 六书智能体端到端测试汇总", "", f"快照：`{snapshot}`", "", f"完成任务：**{len(rows)}/24**；校验错误：**{len(errors)}**。", "", "| 书 | 任务 | Pass | Critical | High | Medium | 状态 |", "|---|---:|---:|---:|---:|---:|---|"]
    for book in book_rows:
        lines.append(f"| {book['book']} | {book['tasks']} | {book['passed']} | {book['critical']} | {book['high']} | {book['medium']} | {book['status']} |")
    lines += ["", "## 路径实锚点校验", "", f"共检查 **{selected_path_count}** 条 `selected_path`，真实存在 **{valid_selected_path_count}** 条。执行器原先行号—标题式伪锚点已由主审机械规范，见各 e2e JSON 的 `main_review`。", "", "## 七项检查通过率", "", "| 检查 | 通过率 |", "|---|---:|"]
    for key, value in result["criteria_pass_rates"].items():
        lines.append(f"| {key} | {value}% |")
    lines += ["", "## 失败任务", ""]
    failures = [row for row in rows if row["severity"] != "Pass"]
    if not failures:
        lines.append("当前无已记录失败任务。")
    for row in failures:
        lines.append(f"- {row['book']}／{row['task_type']}：{row['severity']}；{row['failure_modes']}；建议：{row['recommended_book_fix']}")
    lines += ["", "本汇总是机器任务测试，不代替真人试读、专业审读、读屏／移动端实测或热线拨测。", ""]
    (AUDITS / "E2E_SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"valid": result["valid"], "completed_tasks": len(rows), "errors": errors[:30], "severity_counts": result["severity_counts"], "criteria_pass_rates": result["criteria_pass_rates"], "path_audit": result["path_audit"]}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
