#!/usr/bin/env python3
"""
法律版本监控：扫描 laws/ 下法律文件的 frontmatter，生成更新提醒报告。

检测项：
  1. 生效日到期提醒 —— effective_date 已过但 status 仍标注"尚未施行/即将施行"的文件
  2. 待核验清单 —— status 含"待官方核验"的深度导读版文件统计
  3. 内置观察清单（WATCHLIST）—— 已知修法节点到期后提示人工核对
  4. frontmatter 完整性 —— 缺失 title/status/effective_date 的文件

用法：
    python3 scripts/monitor-law-updates.py            # 输出到 stdout
    python3 scripts/monitor-law-updates.py --report   # 写入 reports/law-monitor-YYYY-MM-DD.md
    python3 scripts/monitor-law-updates.py --ci       # CI 模式：有到期项时退出码 1（触发 issue）
"""

import argparse
import datetime
import sys
from pathlib import Path

from law_metadata import DATE_VALUE_RE, extract_frontmatter, validate_laws_frontmatter

ROOT = Path(__file__).resolve().parent.parent
LAWS_DIR = ROOT / "laws"

# 已知修法/生效节点观察清单：到期后提示人工核对官方文本（flk.npc.gov.cn）
# 格式：(检查日期, 事项, 影响文件)
WATCHLIST = [
    ("2024-03-01", "刑法修正案（十二）施行——正文整合待官方文本核验", "laws/中华人民共和国刑法.md"),
    ("2024-12-01", "关税法施行，进出口关税条例废止", "laws/中华人民共和国关税法.md"),
    ("2025-01-01", "学位法/能源法施行；学位条例废止", "laws/中华人民共和国学位法.md"),
    ("2025-02-01", "民法典婚姻家庭编解释（二）施行", "laws/judicial-interpretations/最高法民法典婚姻家庭编解释二.md"),
    ("2025-03-01", "文物保护法（2024修订）施行", "laws/中华人民共和国文物保护法.md"),
    ("2026-01-01", "增值税法施行，增值税暂行条例废止；治安管理处罚法（2025修订）施行", "laws/中华人民共和国增值税法.md"),
    ("2026-06-01", "教师法修订进展年度核查（草案审议中）", "laws/中华人民共和国教师法.md"),
    ("2027-01-01", "REPEALED.md 年度全面核对（对照国家法律法规数据库废止标记）", "laws/REPEALED.md"),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="写入 reports/ 报告文件")
    ap.add_argument("--ci", action="store_true", help="CI 模式：有到期项时退出码 1")
    args = ap.parse_args()

    today = datetime.date.today()
    md_files = sorted(LAWS_DIR.rglob("*.md"))

    pending_effective = []   # 生效日已过但 status 疑似未更新
    unverified = []          # 待官方核验
    missing_meta = []        # frontmatter 必填缺失
    meta_warnings = []       # frontmatter 建议补充
    due_watch = []           # 观察清单到期

    for p in md_files:
        rel = p.relative_to(ROOT)
        if p.name in ("README.md", "REPEALED.md", "SOURCES.md", "VERIFICATION_STATUS.md"):
            continue
        fm = extract_frontmatter(p)
        if fm is None:
            missing_meta.append(f"{rel}（无 frontmatter）")
            continue
        errors, warnings = validate_laws_frontmatter(fm)
        for error in errors:
            missing_meta.append(f"{rel}（{error}）")
        for warning in warnings:
            meta_warnings.append(f"{rel}（{warning}）")
        status = fm.get("status", "")
        if "待官方核验" in status or "待核验" in status:
            unverified.append(str(rel))
        eff = fm.get("effective_date", "")
        if isinstance(eff, str) and DATE_VALUE_RE.match(eff):
            eff_date = datetime.date.fromisoformat(eff)
            if eff_date > today and any(k in status for k in ("有效", "已核验")):
                pending_effective.append(f"{rel}：effective_date={eff} 未到但 status 已标'{status[:20]}…'")
            if eff_date <= today and any(k in status for k in ("尚未施行", "即将施行")):
                pending_effective.append(f"{rel}：effective_date={eff} 已到，status 仍为'{status[:20]}…'，需更新")

    for date_str, item, target in WATCHLIST:
        if datetime.date.fromisoformat(date_str) <= today:
            due_watch.append(f"[{date_str}] {item} → `{target}`")

    lines = [
        f"# 法律版本监控报告（{today.isoformat()}）",
        "",
        f"- 扫描文件：{len(md_files)} 个（laws/ 递归）",
        f"- 待核验（深度导读版）：{len(unverified)} 个",
        f"- 生效日状态异常：{len(pending_effective)} 个",
        f"- 观察清单到期项：{len(due_watch)} 个",
        f"- frontmatter 异常：{len(missing_meta)} 个",
        f"- frontmatter 建议补充：{len(meta_warnings)} 个",
        "",
    ]
    if due_watch:
        lines += ["## ⏰ 观察清单到期（需人工核对官方文本）", ""] + [f"- {x}" for x in due_watch] + [""]
    if pending_effective:
        lines += ["## ⚠️ 生效日与状态不一致", ""] + [f"- {x}" for x in pending_effective] + [""]
    if missing_meta:
        lines += ["## 🧩 frontmatter 待补", ""] + [f"- {x}" for x in missing_meta] + [""]
    if meta_warnings:
        lines += ["## 📝 frontmatter 建议补充", ""] + [f"- {x}" for x in meta_warnings] + [""]
    if unverified:
        lines += ["## 📋 待核验清单（按核验优先级推进补录全文）", ""] + [f"- {x}" for x in sorted(unverified)] + [""]
    lines.append("*核验来源：国家法律法规数据库 flk.npc.gov.cn；司法解释以最高法/最高检官网为准。*")

    output = "\n".join(lines)
    print(output)

    if args.report:
        reports_dir = ROOT / "reports"
        reports_dir.mkdir(exist_ok=True)
        out = reports_dir / f"law-monitor-{today.isoformat()}.md"
        out.write_text(output + "\n", encoding="utf-8")
        print(f"\n报告已写入: {out.relative_to(ROOT)}", file=sys.stderr)

    if args.ci and (due_watch or pending_effective or missing_meta):
        sys.exit(1)


if __name__ == "__main__":
    main()
