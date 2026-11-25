#!/usr/bin/env python3
"""Check the six-book revision standard on all 138 chapters."""
from __future__ import annotations

import csv
import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "book"
AUDITS = BOOK / "audits"
CODES = ["bob", "boc", "bol", "bom", "bos", "bot"]
LABELS = ["意图", "适合", "不适合", "输入", "步骤", "产出", "完成检查", "停止", "转介", "来源", "术语与依赖"]
DEPRECATED = [
    "本章尚未修订", "尚未按本记录修订", "原稿这一章做了", "原稿怎么说",
    "命中3条即短板", "命中三条即短板", "延长呼气激活副交感",
    "挥拳甩臂把压力荷尔蒙用掉", "情绪稳定是入场券",
    "站直、开肩、站稳，会提高", "睾酮小幅上升、皮质醇回落",
    "加固对应的神经回路", "90秒法则", "90 秒法则",
    "社会疼痛与物理疼痛脑区高度重叠", "孤独会变成创造",
    "没有分享，创造没有完成", "深夜是本书所有时段里风险最高",
    "普通紧张本来就会随场合熟悉而减轻", "小请求比大表白更容易被接住",
    "在低落期用死亡问题拷问自己，通常只会加重自责",
    "苦难摧毁意义", "资本10—100倍", "代码100—1000倍",
]
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u26FF]")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")

spec = importlib.util.spec_from_file_location("audit_inventory", ROOT / "Tools" / "scripts" / "audit_six_books.py")
inventory = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(inventory)


def local_target(raw: str) -> Path | None:
    raw = raw.strip().split()[0].strip("<>")
    if not raw or raw.startswith(("#", "http://", "https://", "mailto:", "tel:")):
        return None
    return (CURRENT.parent / unquote(raw.split("#", 1)[0])).resolve()


def main() -> None:
    global CURRENT
    errors: list[str] = []
    warnings: list[str] = []
    rows: list[dict] = []
    anchor_cache: dict[Path, set[str]] = {}
    for code in CODES:
        for path in sorted((BOOK / code).glob("Ch*.md")):
            match = re.match(r"Ch(\d{2})_", path.name)
            if not match:
                continue
            CURRENT = path
            number = int(match.group(1))
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()
            rel = str(path.relative_to(ROOT))
            if "## 使用本章" not in text:
                errors.append(f"{rel}: missing 使用本章")
            else:
                first_h2 = text.find("\n## ")
                contract_pos = text.find("## 使用本章")
                if first_h2 + 1 != contract_pos:
                    errors.append(f"{rel}: 使用本章 is not the first H2 section")
            if 'last_updated: "2026-11-24"' not in text and "last_updated: 2026-11-24" not in text:
                errors.append(f"{rel}: last_updated is not 2026-11-24")
            if "estimated_read_time:" not in text:
                errors.append(f"{rel}: missing estimated_read_time")
            contract = text.split("## 使用本章", 1)[1].split("\n## ", 1)[0] if "## 使用本章" in text else ""
            for label in LABELS:
                if f"- **{label}**：" not in contract:
                    errors.append(f"{rel}: task contract missing {label}")
            markers = [int(n) for n in re.findall(r"〔证(\d+)〕", text)]
            first_seen = list(dict.fromkeys(markers))
            table_markers = [int(n) for n in re.findall(r"^\|\s*〔证(\d+)〕", text, re.MULTILINE)]
            if not markers:
                errors.append(f"{rel}: no evidence markers")
            if "依据与可信度" not in text:
                errors.append(f"{rel}: missing evidence table heading")
            if first_seen != list(range(1, len(first_seen) + 1)):
                errors.append(f"{rel}: evidence first-occurrence sequence is {first_seen}")
            if sorted(set(markers)) != sorted(set(table_markers)):
                errors.append(f"{rel}: evidence marker/table mismatch")
            if table_markers != first_seen:
                errors.append(f"{rel}: evidence table order differs from first occurrence")
            if len(table_markers) != len(set(table_markers)):
                errors.append(f"{rel}: duplicate evidence table rows")
            if number in (6, 22):
                for token in ["120", "110", "12356"]:
                    if token not in text:
                        errors.append(f"{rel}: safety chapter missing {token}")
                if "停止" not in text:
                    errors.append(f"{rel}: safety chapter missing stop condition")
            body = text.split("---", 2)[-1]
            for phrase in DEPRECATED:
                if phrase in body:
                    errors.append(f"{rel}: deprecated phrase {phrase}")
            if EMOJI.search(body):
                errors.append(f"{rel}: decorative emoji remains")
            if '"' in body:
                errors.append(f"{rel}: ASCII double quote remains")
            levels = []
            heading_titles = []
            in_fence = False
            for line in lines:
                if FENCE.match(line):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                hmatch = HEADING.match(line)
                if hmatch:
                    levels.append(len(hmatch.group(1)))
                    heading_titles.append(re.sub(r"\s+", " ", hmatch.group(2)).strip().casefold())
            if levels.count(1) != 1:
                errors.append(f"{rel}: H1 count {levels.count(1)}")
            duplicate_headings = len(heading_titles) - len(set(heading_titles))
            if duplicate_headings:
                errors.append(f"{rel}: {duplicate_headings} duplicate headings")
            if any(current > previous + 1 for previous, current in zip(levels, levels[1:])):
                errors.append(f"{rel}: heading level skip")
            if in_fence:
                errors.append(f"{rel}: unclosed fence")
            _, bad_tables = inventory.table_issues(lines)
            if bad_tables:
                errors.append(f"{rel}: {bad_tables} inconsistent table blocks")
            delimiter = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")
            malformed_headers = 0
            index = 0
            while index < len(lines):
                if not (lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2):
                    index += 1
                    continue
                block = []
                while index < len(lines) and lines[index].lstrip().startswith("|") and lines[index].count("|") >= 2:
                    block.append(lines[index])
                    index += 1
                if len(block) < 2 or not delimiter.match(block[1].strip()):
                    malformed_headers += 1
            if malformed_headers:
                errors.append(f"{rel}: {malformed_headers} table headers not followed by delimiter")
            for raw in LINK.findall(text):
                target = local_target(raw)
                if target is None:
                    continue
                if not target.exists():
                    errors.append(f"{rel}: broken local link {raw}")
                    continue
                if "#" in raw and target.suffix.lower() == ".md":
                    if target not in anchor_cache:
                        anchor_cache[target] = inventory.anchor_set(target)
                    fragment = unquote(raw.split("#", 1)[1])
                    if fragment and fragment not in anchor_cache[target]:
                        errors.append(f"{rel}: broken local anchor {raw}")
            paragraphs = [
                len(inventory.CJK.findall(p)) for p in re.split(r"\n\s*\n", body)
                if p.strip() and not p.lstrip().startswith(("#", "|", "```", "~~~", "- ", "* ", "+ "))
            ]
            long_paragraphs = sum(length > 350 for length in paragraphs)
            if long_paragraphs:
                warnings.append(f"{rel}: {long_paragraphs} non-table paragraphs over 350 CJK chars")
            rows.append({
                "path": rel, "book_code": code, "chapter": number,
                "contract_labels": len(LABELS) - sum(f"- **{label}**：" not in contract for label in LABELS),
                "evidence_count": len(first_seen), "long_paragraphs": long_paragraphs,
            })
    result = {
        "valid": not errors,
        "chapters": len(rows),
        "errors": errors,
        "warnings": warnings,
        "rows": rows,
    }
    (AUDITS / "revision_contract_report.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (AUDITS / "revision_contract_summary.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({
        "valid": result["valid"], "chapters": len(rows),
        "error_count": len(errors), "warning_count": len(warnings),
        "errors": errors[:40], "warnings": warnings[:20],
    }, ensure_ascii=False, indent=2))
    raise SystemExit(0 if not errors else 1)


if __name__ == "__main__":
    main()
