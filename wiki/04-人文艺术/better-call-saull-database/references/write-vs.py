#!/usr/bin/env python3
"""
Generate VERIFICATION_STATUS.md for each jurisdiction (us/uk/hk).

Tracks status of each law within a jurisdiction:
  - complete: full body text fetched and embedded
  - scaffold: only frontmatter + URL, body pending
  - error: fetch attempt failed
"""
import os
import re
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
LAWS = ROOT / "laws"

STATUS_MAP = {
    "complete": "正文已抓取",
    "scaffold": "骨架（正文待补充）",
    "error": "抓取失败"
}

JURISDICTIONS = {
    "uk": {"label": "United Kingdom", "short": "UK",
           "source_name": "legislation.gov.uk",
           "source_url": "https://www.legislation.gov.uk/"},
    "us": {"label": "United States", "short": "US",
           "source_name": "Cornell Legal Information Institute",
           "source_url": "https://www.law.cornell.edu/"},
    "hk": {"label": "Hong Kong SAR", "short": "HK",
           "source_name": "e-Legislation Hong Kong",
           "source_url": "https://www.elegislation.gov.hk/"},
}


def categorize(p: Path) -> str:
    """Determine status from frontmatter + file size."""
    try:
        content = p.read_text(encoding='utf-8', errors='replace')
    except Exception:
        return "error"
    if not content.startswith("---"):
        return "scaffold"
    # extract frontmatter
    try:
        fm_end = content.index("---", 3)
        fm = content[3:fm_end]
    except ValueError:
        return "scaffold"
    m = re.search(r"fetch_mode:\s*(\S+)", fm)
    if m:
        mode = m.group(1).strip().strip("'\"")
        return mode
    # fallback: if size > 5KB, treat as complete
    return "complete" if p.stat().st_size > 5000 else "scaffold"


def frontmatter_value(content: str, key: str) -> str:
    fm_end = content.find("---", 3)
    fm = content[3:fm_end] if fm_end > 0 else ""
    for ln in fm.split("\n"):
        if ln.startswith(f"{key}:"):
            return ln.split(":", 1)[1].strip().strip("'\"")
    return ""


def frontmatter_url(content: str) -> str:
    fm_end = content.find("---", 3)
    fm = content[3:fm_end] if fm_end > 0 else ""
    urls = []
    capture = False
    for ln in fm.split("\n"):
        if ln.startswith("urls:"):
            capture = True
            continue
        if capture:
            if ln.startswith("  -"):
                url = ln.strip().lstrip("-").strip()
                urls.append(url)
            elif ln.strip() == "" or ln.startswith(" "):
                continue
            else:
                break
    return urls[0] if urls else ""


def main():
    today = date.today().isoformat()
    for jur, meta in JURISDICTIONS.items():
        jur_dir = LAWS / jur
        if not jur_dir.exists():
            print(f"  skip {jur} (not exists)")
            continue

        files = sorted([f for f in jur_dir.rglob("*.md")
                        if f.name not in ("README.md", "VERIFICATION_STATUS.md")])
        rows = []
        by_status = {"complete": 0, "scaffold": 0, "error": 0}
        for f in files:
            status = categorize(f)
            by_status[status] = by_status.get(status, 0) + 1
            try:
                content = f.read_text(encoding='utf-8', errors='replace')
                id_ = frontmatter_value(content, "id") or ""
                title = frontmatter_value(content, "title") or f.stem
                source_code = frontmatter_value(content, "source_code") or ""
                url = frontmatter_url(content)
            except Exception:
                id_, title, source_code, url = "", f.stem, "", ""
            rel = f.relative_to(jur_dir)
            rows.append((str(rel), title, source_code, status, url))

        total = len(rows)
        complete = by_status.get("complete", 0)
        scaffold = by_status.get("scaffold", 0)
        err = by_status.get("error", 0)

        md = [
            f"# {meta['short']} - 法规核验状态表",
            "",
            f"> **范围**：`laws/{jur}/` 下所有 md 法律文件",
            f"> **数据源**：{meta['source_name']} ({meta['source_url']})",
            f"> **生成时间**：{today}",
            "",
            f"## 状态汇总",
            "",
            f"- **总文件数**：{total}",
            f"- **正文已抓取**：{complete} ({complete/total*100:.1f}%)",
            f"- **骨架（正文待补充）**：{scaffold} ({scaffold/total*100:.1f}%)",
            f"- **抓取失败**：{err}",
            "",
            f"## 状态说明",
            "",
            f"- `complete` = {STATUS_MAP['complete']}",
            f"- `scaffold` = {STATUS_MAP['scaffold']}（frontmatter + 权威链接已就绪，正文待人工或脚本补充）",
            f"- `error` = {STATUS_MAP['error']}",
            "",
            f"## 详细清单（按部门法分）",
            "",
        ]

        # Group by category directory
        by_cat = {}
        for rel, title, source_code, status, url in rows:
            cat = Path(rel).parent.name
            by_cat.setdefault(cat, []).append((rel, title, source_code, status, url))

        for cat in sorted(by_cat.keys()):
            md.append(f"\n### {cat}\n")
            md.append("| 本地文件 | 法规名称 | 来源编码 | 状态 | 权威链接 |")
            md.append("|---|---|---|---|---|")
            for rel, title, source_code, status, url in by_cat[cat]:
                link_field = f"[link]({url})" if url else "—"
                md.append(f"| `{rel}` | {title} | {source_code} | {STATUS_MAP.get(status, status)} | {link_field} |")

        md.append("")
        md.append("---")
        md.append("")
        md.append(f"## 抓取脚本")
        md.append("")
        md.append(f"- 批量抓取脚本：`references/fetch-jurisdiction.py`")
        md.append(f"- 单条抓取：`python3 references/fetch-jurisdiction.py --jurisdiction {jur} --mode scaffold`")
        md.append(f"- 完全抓取：`python3 references/fetch-jurisdiction.py --jurisdiction {jur} --mode full`")
        md.append("")

        out = jur_dir / "VERIFICATION_STATUS.md"
        out.write_text("\n".join(md), encoding="utf-8")
        print(f"  wrote {out} ({total} entries: {complete} complete, {scaffold} scaffold, {err} error)")


if __name__ == "__main__":
    main()
