#!/usr/bin/env python3
"""Download all WeRead highlights to individual markdown files."""

import json, os, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path

API_KEY = os.environ["WEREAD_API_KEY"]
API_URL = "https://i.weread.qq.com/api/agent/gateway"
SKILL_VERSION = "1.0.4"
OUT_DIR = Path(__file__).parent / "笔记"
NOTEBOOKS_FILE = Path("/tmp/weread_notebooks.json")
DELAY = 0.35  # seconds between API calls


def api_call(body: dict) -> dict:
    body["skill_version"] = SKILL_VERSION
    result = subprocess.run(
        ["curl", "-s", "-X", "POST", API_URL,
         "-H", f"Authorization: Bearer {API_KEY}",
         "-H", "Content-Type: application/json",
         "-d", json.dumps(body, ensure_ascii=False)],
        capture_output=True, text=True, timeout=30
    )
    return json.loads(result.stdout)


def safe_filename(title: str) -> str:
    title = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', title)
    title = title.strip('. ')
    if len(title) > 80:
        title = title[:80]
    return title


def ts_to_date(ts):
    if not ts:
        return ''
    try:
        return datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
    except:
        return ''


def fetch_bookmarks(book_id: str) -> dict:
    return api_call({"api_name": "/book/bookmarklist", "bookId": book_id})


def fetch_reviews(book_id: str) -> list:
    all_reviews = []
    synckey = 0
    while True:
        body = {"api_name": "/review/list/mine", "bookid": book_id, "count": 100, "synckey": synckey}
        d = api_call(body)
        if d.get("errcode", 0) != 0:
            break
        reviews = d.get("reviews", [])
        all_reviews.extend(reviews)
        if d.get("hasMore", 0) != 1:
            break
        synckey = d.get("synckey", 0)
        time.sleep(DELAY)
    return all_reviews


def generate_md(book_meta: dict, bookmark_data: dict, reviews: list) -> str:
    book = book_meta.get("book", {})
    title = book.get("title", "未知书名")
    author = book.get("author", "")
    cover = book.get("cover", "")
    category = book.get("category", "")
    book_id = book_meta.get("bookId", "")
    deep_link = book.get("deepLink", "")

    nc = book_meta.get("noteCount", 0)
    rc = book_meta.get("reviewCount", 0)
    bc = book_meta.get("bookmarkCount", 0)
    progress = book_meta.get("readingProgress", "")

    lines = []
    lines.append(f"# 《{title}》")
    lines.append("")
    if author:
        lines.append(f"**作者**：{author}")
    if category:
        lines.append(f"**分类**：{category}")
    if progress:
        lines.append(f"**阅读进度**：{progress}")
    lines.append(f"**笔记统计**：{nc} 条划线 / {rc} 条想法 / {bc} 个书签")
    if deep_link:
        lines.append(f"**链接**：[打开阅读]({deep_link})")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Build chapter map
    chapters = {}
    for ch in bookmark_data.get("chapters", []):
        chapters[ch.get("chapterUid")] = ch.get("title", "")

    # Group bookmarks by chapter
    marks = bookmark_data.get("updated", [])
    by_chapter = {}
    for m in marks:
        uid = m.get("chapterUid", 0)
        by_chapter.setdefault(uid, []).append(m)

    # Build review lookup by range
    review_by_range = {}
    standalone_reviews = []
    for r_item in reviews:
        r = r_item.get("review", {})
        abstract = r.get("abstract", "")
        content = r.get("content", "")
        range_val = r.get("range", "")
        chapter_uid = r.get("chapterUid", 0)
        chapter_name = r.get("chapterName", "")
        create_time = ts_to_date(r.get("createTime", 0))
        star = r.get("star", 0)

        review_obj = {
            "content": content,
            "abstract": abstract,
            "range": range_val,
            "chapterUid": chapter_uid,
            "chapterName": chapter_name,
            "createTime": create_time,
            "star": star,
        }

        if range_val and abstract:
            review_by_range.setdefault(range_val, []).append(review_obj)
        else:
            standalone_reviews.append(review_obj)

    # Sort chapters by chapterIdx if available
    chapter_order = sorted(by_chapter.keys(),
                           key=lambda uid: next(
                               (ch.get("chapterIdx", 0) for ch in bookmark_data.get("chapters", []) if ch.get("chapterUid") == uid),
                               9999
                           ))

    # Write highlights grouped by chapter
    for uid in chapter_order:
        ch_title = chapters.get(uid, f"章节 {uid}")
        items = by_chapter[uid]
        items.sort(key=lambda x: x.get("range", ""))

        lines.append(f"## {ch_title}")
        lines.append("")

        for m in items:
            text = m.get("markText", "")
            create_time = ts_to_date(m.get("createTime", 0))
            range_val = m.get("range", "")

            lines.append(f"> {text}")
            lines.append("")
            if create_time:
                lines.append(f"*{create_time}*")
                lines.append("")

            # Append any reviews tied to this range
            if range_val in review_by_range:
                for rv in review_by_range[range_val]:
                    lines.append(f"**💡 想法**：{rv['content']}")
                    if rv["createTime"]:
                        lines.append(f"*{rv['createTime']}*")
                    lines.append("")

    # Standalone reviews (book reviews, chapter reviews without range)
    if standalone_reviews:
        lines.append("## 书评与想法")
        lines.append("")
        for rv in standalone_reviews:
            if rv.get("chapterName"):
                lines.append(f"### {rv['chapterName']}")
                lines.append("")
            if rv.get("star", 0) > 0:
                lines.append(f"**评分**：{'⭐' * rv['star']}")
                lines.append("")
            lines.append(rv["content"])
            lines.append("")
            if rv["createTime"]:
                lines.append(f"*{rv['createTime']}*")
                lines.append("")

    return "\n".join(lines)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if not NOTEBOOKS_FILE.exists():
        print("Error: notebooks file not found. Run the notebook fetch first.")
        sys.exit(1)

    with open(NOTEBOOKS_FILE) as f:
        all_books = json.load(f)

    total = len(all_books)
    print(f"Starting download of {total} books' highlights to {OUT_DIR}")
    print(f"Delay between calls: {DELAY}s")
    print("")

    success = 0
    errors = []
    skipped = 0

    for i, book_meta in enumerate(all_books, 1):
        book = book_meta.get("book", {})
        title = book.get("title", "未知")
        book_id = book_meta.get("bookId", "")
        nc = book_meta.get("noteCount", 0)

        fname = safe_filename(title)
        fpath = OUT_DIR / f"{fname}.md"

        if fpath.exists() and fpath.stat().st_size > 100:
            skipped += 1
            if i % 50 == 0 or i == total:
                print(f"[{i}/{total}] skipped (exists): {title}")
            continue

        try:
            bookmark_data = fetch_bookmarks(book_id)
            time.sleep(DELAY)
            reviews = fetch_reviews(book_id)
            time.sleep(DELAY)

            if bookmark_data.get("errcode", 0) != 0:
                errors.append((title, bookmark_data.get("errmsg", "bookmarklist error")))
                print(f"[{i}/{total}] ERROR bookmarklist: {title} - {bookmark_data.get('errmsg')}")
                continue

            md = generate_md(book_meta, bookmark_data, reviews)
            fpath.write_text(md, encoding="utf-8")
            success += 1

            if i % 20 == 0 or i == total:
                print(f"[{i}/{total}] ✓ {title} ({nc} highlights, {fpath.stat().st_size} bytes)")

        except Exception as e:
            errors.append((title, str(e)))
            print(f"[{i}/{total}] ERROR: {title} - {e}")

    print(f"\n=== Done ===")
    print(f"Success: {success}")
    print(f"Skipped: {skipped}")
    print(f"Errors: {len(errors)}")
    if errors:
        for title, err in errors[:20]:
            print(f"  - {title}: {err}")


if __name__ == "__main__":
    main()
