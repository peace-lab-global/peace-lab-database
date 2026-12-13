#!/usr/bin/env python3
"""
fetch-full-jurisdiction.py — Fetch complete legal text body for UK/US laws.

For UK: pulls from legislation.gov.uk /<year>/<chapter>/body which contains
        all parts, sections, schedules in a single 200-400KB HTML page.
For US: pulls Cornell LII <title>/<section> page already verified working.

Already-fetched laws (fetch_mode: complete in frontmatter) are skipped.
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
LAWS = ROOT / "laws"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15"


def curl(url: str, timeout: int = 60) -> Optional[str]:
    """Fetch URL content as string."""
    try:
        r = subprocess.run(
            ["curl", "-sSL", "-H", f"User-Agent: {UA}", "--max-time", str(timeout), url],
            capture_output=True, text=True, timeout=timeout + 5
        )
        return r.stdout if r.returncode == 0 else None
    except Exception:
        return None


def strip_tags(s: str) -> str:
    return re.sub(r'<[^>]+>', '', s)


# ===========================================================
# UK: legislation.gov.uk body page parser
# ===========================================================

def parse_uk_body(html: str) -> str:
    """Parse legislation.gov.uk body HTML to clean markdown."""
    # Take from <article> if exists; else whole HTML
    m = re.search(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    body = m.group(1) if m else html

    out = []

    # Match each Part / Section block in order using id="section-N" anchors
    # Find all anchor positions
    anchors = list(re.finditer(r'<a[^>]*id="(section-\d+)"[^>]*></a>', body))
    if not anchors:
        # Fallback to simple clean
        return _simple_clean(body)

    current_part = ""

    for i, anchor in enumerate(anchors):
        end = anchors[i + 1].start() if i + 1 < len(anchors) else len(body)
        block = body[anchor.start():end]

        # Find Part header (h2.LegPart*) just before this anchor
        # Look backwards for the most recent LegPart
        part_match = None
        for j in range(i - 1, -1, -1):
            prev_block_start = anchors[j].start() if j >= 0 else 0
            search_region = body[prev_block_start:anchor.start()]
            part_m = re.search(r'<h2[^>]*class="[^"]*LegPart[^"]*"[^>]*>(.*?)</h2>',
                              search_region, re.DOTALL)
            if part_m:
                part_match = part_m
                break

        if part_match:
            ptext = part_match.group(1)
            pnum = re.search(r'LegPartNo[^>]*>(.*?)</span>', ptext)
            ptitle = re.search(r'LegPartTitle[^>]*>(.*?)</span>', ptext)
            pnum_str = strip_tags(pnum.group(1)).strip() if pnum else ""
            ptitle_str = strip_tags(ptitle.group(1)).strip() if ptitle else ""
            pnum_clean = re.sub(r'\s*<span.*?</span>\s*', '', pnum_str).strip()
            part_heading = f"## {pnum_clean} — {ptitle_str}"
            if part_heading != current_part:
                out.append(f"\n{part_heading}\n")
                current_part = part_heading

        # Section header (h3)
        s_header = re.search(r'<h3[^>]*>(.*?)</h3>', block, re.DOTALL)
        if s_header:
            num_m = re.search(r'LegP1No[^>]*>(.*?)</span>', s_header.group(1))
            # Try multiple title class names
            title_m = None
            for cls in ('LegP1GroupTitleFirst', 'LegP1GroupTitle', 'LegP1GroupText'):
                title_m = re.search(rf'<span[^>]*class="{cls}"[^>]*>(.*?)</span>', s_header.group(1))
                if title_m:
                    break
            snum = strip_tags(num_m.group(1)).strip() if num_m else ""
            stitle = strip_tags(title_m.group(1)).strip() if title_m else ""
            # Clean up
            stitle = re.sub(r'\s*U\.K\.\s*$', '', stitle).strip()
            stitle = re.sub(r'[\[\]]', '', stitle).strip()
            if snum and stitle:
                out.append(f"\n### Section {snum} — {stitle}\n")
            elif snum:
                out.append(f"\n### Section {snum}\n")
            elif stitle:
                out.append(f"\n### {stitle}\n")

        # Subsection paragraphs (LegP2Container)
        for p_m in re.finditer(r'<p[^>]*class="[^"]*LegP2Container[^"]*"[^>]*>(.*?)</p>',
                               block, re.DOTALL):
            sub_text = p_m.group(1)
            sub_no_m = re.search(r'LegLHS[^>]*>(.*?)</span>', sub_text)
            sub_body_m = re.search(r'LegRHS[^>]*>(.*?)</span>', sub_text)
            sub_no = strip_tags(sub_no_m.group(1)).strip() if sub_no_m else ""
            sub_body = strip_tags(sub_body_m.group(1)).strip() if sub_body_m else strip_tags(sub_text)
            sub_body = re.sub(r'\s+', ' ', sub_body)
            # Strip parenthesis around subsection no → we add it back as ()
            sub_no_clean = re.sub(r'[\(\[](.*)[\)\]]', r'\1', sub_no)
            # Also remove U.K. extent notice, etc.
            sub_body = re.sub(r'^\s*U\.K\.\s*$', '', sub_body).strip()
            if sub_no_clean and sub_body:
                out.append(f"**({sub_no_clean})** {sub_body}\n")
            elif sub_body:
                out.append(f"{sub_body}\n")

        # Crossheadings (LegPblock h3)
        for h_m in re.finditer(r'<h3[^>]*class="[^"]*LegPblock[^"]*"[^>]*>(.*?)</h3>', block, re.DOTALL):
            htext = strip_tags(h_m.group(1)).strip()
            htext = re.sub(r'\s*U\.K\.\s*$', '', htext).strip()
            if htext:
                out.append(f"\n**{htext}**\n")

    md = "\n".join(out)

    # Cleanup
    md = re.sub(r'&nbsp;', ' ', md)
    md = re.sub(r'&amp;', '&', md)
    md = re.sub(r'&#x2019;', "'", md)
    md = re.sub(r'&#x2018;', "'", md)
    md = re.sub(r'&#x201C;', '"', md)
    md = re.sub(r'&#x201D;', '"', md)
    md = re.sub(r'&#xA0;', ' ', md)
    md = re.sub(r'&#x2014;', '—', md)
    md = re.sub(r'&#x2013;', '–', md)
    md = re.sub(r'\n{3,}', '\n\n', md)
    md = re.sub(r'[ \t]+', ' ', md)
    return md.strip()


def _simple_clean(html: str) -> str:
    """Fallback simple HTML→text cleanup."""
    html = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL)
    html = re.sub(r'<style[^>]*>.*?</style>', '', html, flags=re.DOTALL)
    html = re.sub(r'<br\s*/?>', '\n', html)
    html = re.sub(r'</p>', '\n\n', html)
    html = re.sub(r'<[^>]+>', '', html)
    html = re.sub(r'&nbsp;', ' ', html)
    html = re.sub(r'&amp;', '&', html)
    html = re.sub(r'\n[ \t]+', '\n', html)
    html = re.sub(r'[ \t]+', ' ', html)
    html = re.sub(r'\n{3,}', '\n\n', html)
    return html.strip()


def fetch_uk_full(url: str) -> Optional[str]:
    """Fetch complete body text for a UK act."""
    # url pattern: https://www.legislation.gov.uk/ukpga/1968/60/contents
    # body url:    https://www.legislation.gov.uk/ukpga/1968/60/body
    # or for uksi: https://www.legislation.gov.uk/uksi/2018/1104/body
    body_url = url.rstrip("/").removesuffix("/contents") + "/body"

    html = curl(body_url, timeout=60)
    if not html:
        return None

    md = parse_uk_body(html)
    if len(md) < 500:
        return None  # too short, probably failed
    return md


# ===========================================================
# US: Cornell LII USC page parser
# ===========================================================

def parse_us_cornell(html: str) -> str:
    """Parse Cornell LII USC section page to markdown."""
    # Identify main content (skip nav, sidebar)
    m = re.search(r'<section[^>]*id="usc"[^>]*>(.*?)</section>', html, re.DOTALL)
    if not m:
        m = re.search(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    body = m.group(1) if m else html

    out = []

    # Find title
    title_m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.DOTALL)
    if title_m:
        title = strip_tags(title_m.group(1)).strip()
        out.append(f"# {title}\n")

    # Subsection (a), (b), ...
    for sub_m in re.finditer(
        r'<p[^>]*class="[^"]*[^"]*"[^>]*id="([^"]*?)"[^>]*>(.*?)</p>',
        body, re.DOTALL):
        pass  # too noisy, direct clean

    # Main paragraphs by content
    # Strip nav/scripts, keep <p> structure
    body = re.sub(r'<script[^>]*>.*?</script>', '', body, flags=re.DOTALL)
    body = re.sub(r'<style[^>]*>.*?</style>', '', body, flags=re.DOTALL)
    body = re.sub(r'<nav[^>]*>.*?</nav>', '', body, flags=re.DOTALL)
    body = re.sub(r'<aside[^>]*>.*?</aside>', '', body, flags=re.DOTALL)
    body = re.sub(r'<br\s*/?>', '\n', body)
    body = re.sub(r'</p>', '\n\n', body)
    body = re.sub(r'<p[^>]*>', '\n\n', body)
    body = re.sub(r'<(?:h[1-6])[^>]*>(.*?)</h[1-6]>', lambda m: '\n\n## ' + strip_tags(m.group(1)).strip() + '\n\n', body, flags=re.DOTALL)
    body = re.sub(r'<[^>]+>', '', body)
    body = re.sub(r'&nbsp;', ' ', body)
    body = re.sub(r'&amp;', '&', body)
    body = re.sub(r'&#x2019;', "'", body)
    body = re.sub(r'&#x2018;', "'", body)
    body = re.sub(r'&#x201C;', '"', body)
    body = re.sub(r'&#x201D;', '"', body)
    body = re.sub(r'&#xA0;', ' ', body)
    body = re.sub(r'&#x2014;', '—', body)
    body = re.sub(r'\n[ \t]+', '\n', body)
    body = re.sub(r'[ \t]+', ' ', body)
    body = re.sub(r'\n{3,}', '\n\n', body)

    # Prepend title if found
    if title_m:
        out_body = body.strip()
        if title in out_body:
            out_body = out_body[out_body.find(title) + len(title):].strip()
        out.append(out_body)
    else:
        out.append(body.strip())

    return "\n".join(out)


def fetch_us_full(url: str) -> Optional[str]:
    """Fetch complete body text for a US Cornell LII page."""
    html = curl(url, timeout=60)
    if not html:
        return None
    md = parse_us_cornell(html)
    if len(md) < 500:
        return None
    return md


# ===========================================================
# Frontmatter update helper
# ===========================================================

def update_frontmatter(md_file: Path, body: str, source_url: str) -> None:
    """Update frontmatter (fetch_mode: complete) and replace body."""
    content = md_file.read_text()
    # Find frontmatter end (the second `---`)
    fm_start = content.find("---")
    if fm_start < 0:
        return
    fm_end = content.find("---", fm_start + 3)
    if fm_end < 0:
        return

    fm = content[fm_start + 3:fm_end]
    new_fm = re.sub(r'fetch_mode:\s*\S+', 'fetch_mode: complete', fm)
    if 'fetch_mode' not in new_fm:
        new_fm = new_fm.rstrip() + "\n"

    title_m = re.search(r'title:\s*(.+)', new_fm)
    title = title_m.group(1).strip().strip("'\"") if title_m else md_file.stem

    new_content = (
        "---\n" + new_fm.strip() + "\n---\n"
        f"\n# {title}\n"
        f"\n> **完整正文已抓取**，来源 {source_url}\n"
        f"> 抓取时间：{date.today().isoformat()}\n"
        f"\n{body}\n"
    )
    md_file.write_text(new_content)


# ===========================================================
# Main
# ===========================================================

def process_manifest_entry(act_tuple):
    """Process a single manifest entry."""
    (id_, title, link_title, category, jur, chapter, source_code, url, fetch_mode) = act_tuple

    if jur == "hk":
        print(f"  SKIP {id_} (HK anti-scrape)")
        return False

    # Find target file: match by id field in frontmatter
    jur_dir = LAWS / jur / category
    files = list(jur_dir.glob("*.md"))
    target = None
    for f in files:
        c = f.read_text()
        # Match by exact id field
        if re.search(rf"^id:\s*{re.escape(id_)}\s*$", c, re.MULTILINE):
            target = f
            break
    if not target:
        # fallback: match by file name containing the stripped title
        for f in files:
            if title.replace(" ", "_") in f.stem or title.replace(" ", "-") in f.stem:
                target = f
                break

    if not target:
        print(f"  SKIP {id_} (file not found)")
        return False

    # Check if already complete
    if 'fetch_mode: complete' in target.read_text()[:1500]:
        print(f"  SKIP {id_} (already complete)")
        return False

    # Fetch
    if jur == "uk":
        body = fetch_uk_full(url)
    elif jur == "us":
        body = fetch_us_full(url)
    else:
        return False

    if not body:
        print(f"  FAIL {id_} (fetch returned None or too short)")
        return False

    update_frontmatter(target, body, url)
    print(f"  WROTE {target.name} ({len(body)} chars)")
    return True


# === Standalone runner: don't depend on fetch-jurisdiction module ===
# Just hard-code a minimal manifest of UK/US acts we know how to handle.
# For batch runs the caller should use fetch-batch.py instead.
import importlib.util
fetch_spec = importlib.util.spec_from_file_location(
    "fetch_jurisdiction", str(ROOT / "references" / "fetch-jurisdiction.py"))
assert fetch_spec is not None
fetch_mod = importlib.util.module_from_spec(fetch_spec)
assert fetch_spec.loader is not None
fetch_spec.loader.exec_module(fetch_mod)
MANIFEST = fetch_mod.MANIFEST


def main():
    target_jur = sys.argv[1] if len(sys.argv) > 1 else "all"
    target_id = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"=== Fetch full body for jurisdictions: {target_jur} (id: {target_id}) ===")
    written = 0
    failed = 0
    skipped = 0
    for act in MANIFEST:
        if target_jur != "all" and act[4] != target_jur:
            continue
        if target_id and act[0] != target_id:
            continue
        if act[4] == "hk":
            skipped += 1
            continue
        try:
            if process_manifest_entry(act):
                written += 1
            else:
                skipped += 1
        except Exception as e:
            print(f"  ERR {act[0]}: {e}")
            failed += 1

    print(f"\nDone: wrote {written}, skipped {skipped}, failed {failed}")


if __name__ == "__main__":
    main()
