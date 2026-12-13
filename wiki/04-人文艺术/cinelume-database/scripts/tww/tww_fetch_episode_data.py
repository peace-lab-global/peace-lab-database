#!/usr/bin/env python3
"""
Fetch episode data from Wikipedia "List of X episodes" pages.
Outputs JSON files to scripts/data/.

Shows supported:
- the-newsroom  -> List of The Newsroom episodes
- house-of-cards -> List of House of Cards episodes
- veep          -> List of Veep episodes
"""

import json
import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "scripts" / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

SHOWS = {
    "the-newsroom": {
        "title": "The Newsroom",
        "wiki_url": "https://en.wikipedia.org/wiki/List_of_The_Newsroom_episodes",
        "seasons": 3,
    },
    "house-of-cards": {
        "title": "House of Cards",
        "wiki_url": "https://en.wikipedia.org/wiki/List_of_House_of_Cards_episodes",
        "seasons": 6,
    },
    "veep": {
        "title": "Veep",
        "wiki_url": "https://en.wikipedia.org/wiki/List_of_Veep_episodes",
        "seasons": 7,
    },
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def slugify(title: str) -> str:
    """Convert episode title to URL-friendly slug."""
    s = title.lower()
    s = re.sub(r"['’]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    return s


def fetch_soup(url: str) -> BeautifulSoup:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def parse_date(text: str) -> str:
    """Normalize Wikipedia date to YYYY-MM-DD or keep original."""
    text = text.strip()
    # Remove references like [1]
    text = re.sub(r"\[\d+\]", "", text).strip()
    # Wikipedia date cells often contain a span with YYYY-MM-DD inside parentheses
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    # Try match Month DD, YYYY
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2}),\s+(\d{4})", text)
    if m:
        month_map = {
            "January": "01", "February": "02", "March": "03", "April": "04",
            "May": "05", "June": "06", "July": "07", "August": "08",
            "September": "09", "October": "10", "November": "11", "December": "12",
        }
        return f"{m.group(3)}-{month_map.get(m.group(1), '01')}-{int(m.group(2)):02d}"
    return text


def clean_name(text: str) -> str:
    """Clean person names: normalize spaces around ampersands."""
    text = re.sub(r"\s*&\s*", " & ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_episodes_from_table(table: BeautifulSoup, season: int) -> list[dict]:
    """Extract episode rows from a Wikipedia episode table.

    Wikipedia "List of episodes" tables often use a two-row format per episode:
    row 1 = metadata, row 2 = short summary.
    """
    episodes = []
    rows = table.find_all("tr")[1:]  # skip header
    i = 0
    while i < len(rows):
        row = rows[i]
        cells = row.find_all(["td", "th"])
        if len(cells) < 5:
            i += 1
            continue

        texts = [re.sub(r"\[\d+\]", "", c.get_text(strip=True)).strip() for c in cells]

        # Wikipedia tables typically have: No. overall, No. in season, Title, ...
        # Use second column as the season episode number when present.
        try:
            overall_no = re.sub(r"\D", "", texts[0])
            season_no = re.sub(r"\D", "", texts[1])
        except IndexError:
            i += 1
            continue

        if not overall_no or not season_no:
            i += 1
            continue

        try:
            no_in_season = int(season_no)
        except ValueError:
            i += 1
            continue

        # Typical order: overall, season, title, director, writer, airdate, viewers
        if len(texts) >= 7:
            title = texts[2].strip('"')
            directed_by = clean_name(texts[3])
            written_by = clean_name(texts[4])
            air_date = parse_date(texts[5])
        else:
            title = texts[1].strip('"')
            directed_by = clean_name(texts[2])
            written_by = clean_name(texts[3])
            air_date = parse_date(texts[4])

        # Look for summary in next row if it has a single wide cell
        summary = ""
        if i + 1 < len(rows):
            next_cells = rows[i + 1].find_all(["td", "th"])
            if len(next_cells) == 1:
                summary = re.sub(r"\[\d+\]", "", next_cells[0].get_text(" ", strip=True)).strip()
                i += 1

        # Clean title of footnote markers like [a]
        title = re.sub(r"\[\w+\]\s*$", "", title).strip()

        episodes.append({
            "season": season,
            "episode": no_in_season,
            "overall": overall_no,
            "title": title,
            "title_zh": "",
            "directed_by": directed_by,
            "written_by": written_by,
            "air_date": air_date,
            "summary": summary,
            "slug": slugify(title),
        })
        i += 1

    return episodes


def fetch_show(show_key: str) -> list[dict]:
    config = SHOWS[show_key]
    print(f"Fetching {config['title']} from {config['wiki_url']}")
    soup = fetch_soup(config["wiki_url"])

    # Wikipedia "List of X episodes" has one table per season inside the Episodes section.
    # Strategy: find all wikitable plainrowheaders tables that contain episode rows.
    all_episodes = []
    season = 1
    for table in soup.find_all("table", class_="wikitable"):
        # Skip non-episode tables by checking header text
        header_text = table.get_text(strip=True)[:120]
        if "No." not in header_text or "Title" not in header_text:
            continue
        if "Season" in header_text and "Episodes" in header_text and "Originally" in header_text:
            continue
        eps = extract_episodes_from_table(table, season)
        if eps:
            print(f"  Season {season}: {len(eps)} episodes")
            all_episodes.extend(eps)
            season += 1
            if season > config["seasons"]:
                break
        time.sleep(0.3)

    return all_episodes


def main():
    if len(sys.argv) > 1:
        show_keys = sys.argv[1:]
    else:
        show_keys = list(SHOWS.keys())

    for show_key in show_keys:
        if show_key not in SHOWS:
            print(f"Unknown show: {show_key}")
            continue
        episodes = fetch_show(show_key)
        out_path = DATA_DIR / f"{show_key.replace('-', '_')}_episodes.json"
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(episodes, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(episodes)} episodes to {out_path}")


if __name__ == "__main__":
    main()
