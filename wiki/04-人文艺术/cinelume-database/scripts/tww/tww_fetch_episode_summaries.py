#!/usr/bin/env python3
"""
Fetch episode summaries from Fandom via the MediaWiki API.
Enriches existing JSON files produced by tww_fetch_episode_data.py.
"""

import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "scripts" / "data"

SHOWS = {
    "the-newsroom": {
        "api_base": "https://thenewsroom.fandom.com/api.php",
    },
    "house-of-cards": {
        "api_base": "https://houseofcards.fandom.com/api.php",
    },
    "veep": {
        "api_base": "https://veep.fandom.com/api.php",
    },
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
}


def fandom_page_title(title: str) -> str:
    """Build Fandom page title from episode title."""
    return title.replace(" ", "_")


def clean_wikitext_summary(text: str) -> str:
    """Extract plain text summary from wikitext section."""
    # Remove wiki markup
    text = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"'''?([^']+?)'''?", r"\1", text)
    text = re.sub(r"\{\{[^}]+\}\}", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"File:[^|]+", "", text)
    text = re.sub(r"\[\d+\]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_summary(wikitext: str) -> str:
    """Extract summary from wikitext, looking for Summary/Synopsis/Plot sections."""
    for heading in ["== Summary ==", "== Synopsis ==", "== Plot ==", "== About ==", "== Overview =="]:
        idx = wikitext.find(heading)
        if idx != -1:
            start = idx + len(heading)
            # Find next section or end
            next_section = re.search(r"\n==\s", wikitext[start:])
            if next_section:
                section = wikitext[start:start + next_section.start()]
            else:
                section = wikitext[start:]
            cleaned = clean_wikitext_summary(section)
            if len(cleaned) > 30:
                return cleaned

    # Fallback: first substantial paragraph after intro templates
    lines = wikitext.split("\n")
    for line in lines:
        line = line.strip()
        if not line or line.startswith("==") or line.startswith("|") or line.startswith("{"):
            continue
        cleaned = clean_wikitext_summary(line)
        if len(cleaned) > 60:
            return cleaned
    return ""


def fetch_summary(api_base: str, title: str) -> str:
    page = fandom_page_title(title)
    params = {
        "action": "parse",
        "page": page,
        "prop": "wikitext",
        "format": "json",
    }
    try:
        resp = requests.get(api_base, headers=HEADERS, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        wikitext = data.get("parse", {}).get("wikitext", {}).get("*", "")
        if not wikitext:
            return ""
        return extract_summary(wikitext)
    except Exception as e:
        print(f"    ERROR fetching summary for {title}: {e}")
        return ""


def enrich_show(show_key: str):
    config = SHOWS[show_key]
    json_path = DATA_DIR / f"{show_key.replace('-', '_')}_episodes.json"
    with open(json_path, encoding="utf-8") as f:
        episodes = json.load(f)

    print(f"Enriching {show_key}: {len(episodes)} episodes")
    missing = sum(1 for ep in episodes if not ep.get("summary"))
    print(f"  {missing} episodes currently missing summary")

    for i, ep in enumerate(episodes):
        if ep.get("summary") and len(ep["summary"]) > 50:
            continue

        title = ep["title"]
        summary = fetch_summary(config["api_base"], title)
        if summary:
            ep["summary"] = summary
        print(f"  {ep['season']}x{ep['episode']:02d} {title} — {'OK' if summary else 'EMPTY'}")
        time.sleep(0.4)

        if (i + 1) % 10 == 0:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(episodes, f, ensure_ascii=False, indent=2)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(episodes, f, ensure_ascii=False, indent=2)
    print(f"Saved {json_path}")


def main():
    if len(sys.argv) > 1:
        show_keys = sys.argv[1:]
    else:
        show_keys = list(SHOWS.keys())

    for show_key in show_keys:
        if show_key not in SHOWS:
            print(f"Unknown show: {show_key}")
            continue
        enrich_show(show_key)


if __name__ == "__main__":
    main()
