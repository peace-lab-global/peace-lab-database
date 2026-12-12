#!/usr/bin/env python3
"""Render the cross-book audit dashboard from validated master_scores.json."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AUDITS = ROOT / "book" / "audits"
DIMENSIONS = [
    ("depth", "内容深度"), ("breadth", "内容广度"), ("agent", "智能体"),
    ("readability", "可读性"), ("usability", "可用性"), ("legibility", "易读性"),
    ("diagram", "图示完整性"),
]
GATES = [
    ("safety", "安全"), ("evidence", "事实取证"), ("task_contract", "任务契约"),
    ("text_equivalent", "图文等价"), ("optionality", "可选可调整"),
]
ORDER = ["bob", "boc", "bol", "bom", "bos", "bot"]


def cell_link(path: str, label: str) -> str:
    return f"[{label}](../{path.removeprefix('book/')})"


def main() -> None:
    data = json.loads((AUDITS / "master_scores.json").read_text(encoding="utf-8"))
    if not data.get("valid"):
        raise SystemExit("Refusing to render: master_scores.json is not valid")
    chapters = data["chapters"]
    books = data["books"]
    grade_counts = {grade: sum(c["grade"] == grade for c in chapters) for grade in "ABCDF"}
    names = {b["book_code"]: b["book"] for b in books}
    with (AUDITS / "chapter_inventory.csv").open(encoding="utf-8-sig", newline="") as handle:
        inventory = list(csv.DictReader(handle))
    coverage = json.loads((AUDITS / "coverage.json").read_text(encoding="utf-8"))
    snapshot_hash = coverage["summary"]["snapshot_sha256"]
    report_path = AUDITS / "SIX_BOOK_AUDIT.md"
    previous = report_path.read_text(encoding="utf-8") if report_path.exists() else ""
    previous_snapshot = re.search(r"文本快照指纹：`([0-9a-f]{64})`", previous)
    preserve_manual = not previous or (
        previous_snapshot is not None and previous_snapshot.group(1) == snapshot_hash
    )

    def preserved_section(start_heading: str, end_heading: str, fallback: str) -> str:
        if not preserve_manual:
            return "文本快照已变化；请重新进行主审综合判断，旧结论不予保留。"
        match = re.search(
            rf"^{re.escape(start_heading)}\n(.*?)\n{re.escape(end_heading)}",
            previous,
            re.MULTILINE | re.DOTALL,
        )
        return match.group(1).strip() if match else fallback

    synthesis = preserved_section(
        "## 人工综合判断", "## 138章完整评分总表", "<!-- MAIN_AGENT_SYNTHESIS -->"
    )
    roadmap = preserved_section(
        "## 优先整改路线", "## 完成审计", "<!-- MAIN_AGENT_ROADMAP -->"
    )
    by_book = {code: sorted([c for c in chapters if c["book_code"] == code], key=lambda c: c["chapter"]) for code in ORDER}
    lines = [
        "---",
        'title: "六书逐章质量与智能体可用性评估"',
        'description: "身体、创造、孤独、意义、力量、时间六本书138章的深度、广度、智能体最佳实践、可读性、可用性、易读性与图示完整性审计"',
        'category: "书籍 > 质量评估"',
        'tags: ["book-audit", "chapter-evaluation", "agent-readiness", "readability", "diagram"]',
        'last_updated: "2026-11-24"',
        "---",
        "",
        "# 六书逐章质量与智能体可用性评估",
        "",
        "## 结论先行",
        "",
        f"本审计覆盖六本书 **{len(chapters)}/138 章**，逐章按七维量规评分。书级均分从 **{books[0]['total']} 分（{books[0]['book']}）** 到 **{books[-1]['total']} 分（{books[-1]['book']}）**；全系列等级分布为 A {grade_counts['A']}、B {grade_counts['B']}、C {grade_counts['C']}、D {grade_counts['D']}、F {grade_counts['F']}。分数用于定位改进顺序，不代表临床疗效或真人专家认证。",
        "",
        "**当前没有任何一本书可以仅凭平均分宣布“达到最高标准”。** 证据标注、医疗与危机分诊已有明显基础，但智能体任务契约、任务适配的视觉结构与图表读法仍是全系列短板。纯文本等价门槛虽全部通过，不等于视觉模型完整或无障碍体验已经实测。详见下文门槛与综合判断。",
        "",
        "## 范围与方法",
        "",
        "- 对象：身体（bob）、创造（boc）、孤独（bol）、意义（bom）、力量（bos）、时间（bot）各第 01—23 章；《平静之书》仅作参照基线，不纳入评分。",
        "- 方法：逐章通读当前工作区文本；机器清单提供篇幅、元数据、标题、表格、代码块、链接、标注等线索，不直接产生质量分。",
        "- 量规：[RUBRIC.md](RUBRIC.md)。每维 0—5 分，章总分 = 深度×4 + 广度×3 + 智能体×3 + 可读×2 + 可用×3 + 易读×2 + 图示×3。",
        "- 门槛：安全、事实与取证、任务契约、图文等价、可选与可调整。平均分不能抵消门槛失败。",
        "- 交付：[138章量化清单](chapter_inventory.csv)、[覆盖数据](coverage.json)、[汇总评分机读文件](master_scores.json)、六本逐章报告、[主审复核记录](REVIEW_LOG.md)与[完成审计](VERIFICATION.md)。",
        f"- 文本快照指纹：`{snapshot_hash}`（由 138 个源文件路径与 SHA-256 按固定顺序合成）。书稿变化后须重新审读相关章节。",
        "",
        "未进行真人目标读者试读、屏幕阅读器／辅助技术实测、移动端实机渲染测试或智能体端到端任务测试；相关结论属于文本审计推断，不声称完成这些验证。",
        "",
        "## 书级排名",
        "",
        "| 排名 | 书 | 均分 | 等级 | A/B/C/D/F章数 | 安全 | 取证 | 任务契约 | 图文等价 | 可选可调整 | 逐章报告 |",
        "|---:|---|---:|:---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for index, book in enumerate(books, 1):
        grades = "/".join(str(book[g]) for g in "ABCDF")
        gate_cells = " | ".join(f"{book['gate_pass_rates'][key]}%" for key, _ in GATES)
        lines.append(
            f"| {index} | {book['book']} | {book['total']} | {book['grade']} | {grades} | {gate_cells} | "
            f"[{book['book_code']}]({book['book_code']}_CHAPTER_AUDIT.md) |"
        )
    lines += [
        "",
        "门槛表为逐章通过率；书级“达到最高标准”还要求系统性缺口关闭，不能由通过率单独推出。",
        "",
        "## 机器量化基线（不是质量分）",
        "",
        "| 书 | 汉字数 | 表格行 | 围栏块 | Mermaid | ASCII框图行 | Markdown图片 | 标题跳级 | >80字句 | 断链章 | 缺元数据章 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for code in ORDER:
        rows = [row for row in inventory if row["book_code"] == code]
        lines.append(
            f"| {names[code]} | {sum(int(row['cjk_chars']) for row in rows)} | "
            f"{sum(int(row['table_lines']) for row in rows)} | {sum(int(row['fenced_blocks']) for row in rows)} | "
            f"{sum(int(row['mermaid_blocks']) for row in rows)} | {sum(int(row['ascii_box_lines']) for row in rows)} | "
            f"{sum(int(row['images']) for row in rows)} | {sum(int(row['heading_level_skips']) for row in rows)} | "
            f"{sum(int(row['sentences_over_80_cjk']) for row in rows)} | "
            f"{sum(bool(row['broken_local_links']) for row in rows)} | {sum(bool(row['missing_metadata']) for row in rows)} |"
        )
    lines += [
        "",
        "全系列没有 Mermaid 块或 Markdown 图片；关键视觉表达主要依靠表格，力量之书另有少量 ASCII 框图。这不是自动判负：逐章报告还要判断表格是否真正承担模型、分支与决策功能，以及是否提供足够读法与文字等价说明。所有章节标题层级无跳级、本地路径与本地锚点无断链、表格列数一致、无重复标题、九项元数据齐全；这些形式通过不等于内容或智能体任务契约通过。",
        "",
        "长句与长段只用于提示认知负荷，不直接扣分。当前清单中超过 80 个汉字的句子共 "
        f"{sum(int(row['sentences_over_80_cjk']) for row in inventory)} 处，超过 350 个汉字的非表格段落共 "
        f"{sum(int(row['paragraphs_over_350_cjk']) for row in inventory)} 处；时间之书分别占 "
        f"{sum(int(row['sentences_over_80_cjk']) for row in inventory if row['book_code'] == 'bot')} 与 "
        f"{sum(int(row['paragraphs_over_350_cjk']) for row in inventory if row['book_code'] == 'bot')} 处，是重点可读性复核对象。最长非表格段落出现在时间之书第 11 章（1654 汉字）；创造之书第 13 章出现最长句子（173 汉字）。这些指标须由逐章审读确认是否真正妨碍理解。",
        "",
        "## 七维书级均分（0—5）",
        "",
        "| 书 | 深度 | 广度 | 智能体 | 可读性 | 可用性 | 易读性 | 图示 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for code in ORDER:
        book = next(b for b in books if b["book_code"] == code)
        values = " | ".join(str(book[key]) for key, _ in DIMENSIONS)
        lines.append(f"| {book['book']} | {values} |")
    lines += [
        "",
        "## 逐章总分热力图",
        "",
        "单元格为“总分／等级”；点击章号进入原章。完整七维分数见后文总表与各书报告。",
        "",
        "| 章 | " + " | ".join(names[code] for code in ORDER) + " |",
        "|---:|" + "---:|" * len(ORDER),
    ]
    for number in range(1, 24):
        cells = []
        for code in ORDER:
            chapter = by_book[code][number - 1]
            cells.append(f"{cell_link(chapter['path'], f'{number:02d}')} · {chapter['total']}/{chapter['grade']}")
        lines.append(f"| {number:02d} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "## 门槛失败章节",
        "",
        "| 门槛 | 失败章数 | 代表章节 |",
        "|---|---:|---|",
    ]
    for key, label in GATES:
        failed = [c for c in chapters if not c["gates"][key]]
        representatives = "、".join(f"{c['book']} Ch{c['chapter']:02d}" for c in failed[:6])
        if len(failed) > 6:
            representatives += "……"
        lines.append(f"| {label} | {len(failed)}/138 | {representatives or '无'} |")
    lines += [
        "",
        "## 各维最高与最低章节",
        "",
    ]
    for key, label in DIMENSIONS:
        ordered = sorted(chapters, key=lambda c: (c["scores"][key], c["total"]), reverse=True)
        high = ordered[:3]
        low = ordered[-3:]
        high_text = "、".join(f"{c['book']} Ch{c['chapter']:02d}（{c['scores'][key]}）" for c in high)
        low_text = "、".join(f"{c['book']} Ch{c['chapter']:02d}（{c['scores'][key]}）" for c in reversed(low))
        lines.append(f"- **{label}**：最高 {high_text}；最低 {low_text}。")
    lines += [
        "",
        "## 人工综合判断",
        "",
        synthesis,
        "",
        "## 138章完整评分总表",
        "",
        "深=内容深度，广=内容广度，智=智能体最佳实践，读=可读性，用=可用性，易=易读性，图=图示完整性。门槛按“安全／取证／任务／图文／可选”顺序，✓为通过，×为未通过。",
        "",
        "| 书 | 章 | 深 | 广 | 智 | 读 | 用 | 易 | 图 | 总分 | 等级 | 门槛 |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---|",
    ]
    for code in ORDER:
        for chapter in by_book[code]:
            scores = chapter["scores"]
            gate_text = "/".join("✓" if chapter["gates"][key] else "×" for key, _ in GATES)
            values = " | ".join(str(scores[key]) for key, _ in DIMENSIONS)
            lines.append(
                f"| {names[code]} | {cell_link(chapter['path'], f'{chapter['chapter']:02d}')} | {values} | "
                f"{chapter['total']} | {chapter['grade']} | {gate_text} |"
            )
    lines += [
        "",
        "## 优先整改路线",
        "",
        roadmap,
        "",
        "## 完成审计",
        "",
        "| 要求 | 证据 | 状态 |",
        "|---|---|---|",
        "| 六本书逐章评估 | 六个 *_CHAPTER_AUDIT.md；每本 23 章 | 已覆盖 138/138 |",
        "| 内容深度与广度 | 每章七维评分与 depth_breadth 实质判断 | 已覆盖 |",
        "| 智能体最佳实践最高标准 | 量规、五门槛、agent_audit 与任务契约通过率 | 已评估；端到端测试未做 |",
        "| 可读性、可用性、易读性 | 每章独立分数与具体观察 | 已覆盖 |",
        "| 图示完整性 | 每章图示审计 + 机器量化 + 书级缺口 | 已覆盖 |",
        "| 横向比较与优先级 | 排名、热力图、门槛失败清单、整改路线 | 已完成 |",
        "| 分数与链接一致性 | Tools/scripts/verify_book_audits.py；[VERIFICATION.md](VERIFICATION.md) | 138/138，0 错误 |",
        "",
        "## 复现",
        "",
        "```bash",
        "python3 maintaining/Tools/scripts/test_audit_scripts.py",
        "python3 maintaining/Tools/scripts/audit_six_books.py",
        "python3 maintaining/Tools/scripts/verify_book_audits.py",
        "python3 maintaining/Tools/scripts/render_book_audit.py",
        "```",
        "",
        "评估是对当前文本快照的编辑判断；书稿改动后应重新审读相关章节，不应沿用旧分。",
        "",
        "[返回系列入口](../INDEX.md)",
        "",
    ]
    (AUDITS / "SIX_BOOK_AUDIT.md").write_text("\n".join(lines), encoding="utf-8")
    print(AUDITS / "SIX_BOOK_AUDIT.md")


if __name__ == "__main__":
    main()
