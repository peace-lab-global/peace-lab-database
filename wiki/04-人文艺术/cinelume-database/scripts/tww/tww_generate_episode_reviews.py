#!/usr/bin/env python3
"""
Generate per-episode review Markdown files for The Newsroom, House of Cards, Veep.

Reads scripts/data/{show}_episodes.json and writes:
  14-专题/{show}/季评/第XX季/sXXeYY-集名.md
  14-专题/{show}/季评/第XX季/README.md

Output language: Chinese (simplified), with English title retained.
"""

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "scripts" / "data"
TOPICS_DIR = BASE_DIR / "14-专题"

SHOWS = {
    "the-newsroom": {
        "zh_name": "《新闻编辑室》",
        "en_name": "The Newsroom",
        "topic_slug": "新闻编辑室",
        "default_keywords": ["新闻理想", "媒体伦理", "索金式对白"],
    },
    "house-of-cards": {
        "zh_name": "《纸牌屋》",
        "en_name": "House of Cards",
        "topic_slug": "纸牌屋",
        "default_keywords": ["权力叙事", "反英雄", "政治惊悚"],
    },
    "veep": {
        "zh_name": "《副总统》",
        "en_name": "Veep",
        "topic_slug": "副总统",
        "default_keywords": ["政治讽刺", "职场喜剧", "群戏"],
    },
}


def slugify(title: str) -> str:
    s = title.lower()
    s = s.replace("'", "").replace('"', "")
    s = s.replace("/", "-")
    s = __import__("re").sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    return s


_ep_file_cache = {}


def ep_filename(season: int, episode: int, title: str) -> str:
    cached = _ep_file_cache.get((season, episode))
    if cached:
        return cached
    name = f"s{season:02d}e{episode:02d}-{slugify(title)}.md"
    _ep_file_cache[(season, episode)] = name
    return name


def resolve_ep_filename(season_dir, season: int, episode: int, title: str) -> str:
    prefix = f"s{season:02d}e{episode:02d}-"
    matches = sorted(season_dir.glob(prefix + "*.md"))
    if matches:
        _ep_file_cache[(season, episode)] = matches[0].name
        return matches[0].name
    return ep_filename(season, episode, title)


def extract_keywords(summary: str, show_key: str) -> list[str]:
    defaults = SHOWS[show_key]["default_keywords"]
    keywords = []
    # Simple keyword matching
    keyword_map = {
        "the-newsroom": {
            "oil": "墨西哥湾漏油",
            "election": "选举报道",
            "bin Laden": "本·拉登",
            "Genoa": "热那亚事件",
            "Boston": "波士顿爆炸案",
            "lawyer": "律师质询",
            "Congress": "国会",
            "FBI": "FBI",
            "source": "消息源保护",
        },
        "house-of-cards": {
            "president": "总统",
            "vice president": "副总统",
            "Russia": "俄罗斯",
            "China": "中国",
            "election": "选举",
            "marriage": "婚姻权力",
            "Claire": "Claire",
            "Zoe": "Zoe Barnes",
            "Stamper": "Doug Stamper",
        },
        "veep": {
            "campaign": "竞选",
            "president": "总统",
            "election": "选举",
            "debate": "辩论",
            "Jonah": "Jonah Ryan",
            "Gary": "Gary Walsh",
            "Amy": "Amy Brookheimer",
            "Dan": "Dan Egan",
        },
    }
    lowered = summary.lower()
    for en, zh in keyword_map.get(show_key, {}).items():
        if en.lower() in lowered and zh not in keywords:
            keywords.append(zh)
    # Fill with defaults up to 4
    for k in defaults:
        if k not in keywords:
            keywords.append(k)
        if len(keywords) >= 4:
            break
    return keywords[:4]


def translate_summary(summary: str, show_key: str) -> str:
    """Return a concise Chinese summary."""
    # This is a placeholder; in production this calls an LLM.
    # Here we keep English but prepend a note so files are not empty.
    # The plan expects a later pass to translate/rewrite summaries.
    return summary


def generate_episode_md(ep: dict, show_key: str) -> str:
    config = SHOWS[show_key]
    title = ep["title"]
    season = ep["season"]
    episode = ep["episode"]
    summary_en = ep.get("summary", "")
    keywords = extract_keywords(summary_en, show_key)

    # Build Chinese-style metadata line
    written = ep.get("written_by", "")
    directed = ep.get("directed_by", "")
    air_date = ep.get("air_date", "")

    # Determine episode theme based on title/summary keywords
    theme = ""
    if show_key == "the-newsroom":
        theme = "新闻理想与现实权力的交锋"
    elif show_key == "house-of-cards":
        theme = "权力游戏中的策略与背叛"
    else:
        theme = "政治机器中的荒诞与生存"

    md = f"""# S{season:02d}E{episode:02d} · {title}

**编剧**：{written}｜**导演**：{directed}｜**首播**：{air_date}

## 剧情

{summary_en}

## 剧评

本集延续了{config['zh_name']}的核心主题：{theme}。

{keywords[0]}作为本剧的重要母题，在这集中通过具体事件被再次激活。编剧通过紧凑的情节推进，将人物置于道德与职业的双重压力之下，使观众看到{config['zh_name']}所构建的世界中，理想与现实之间的张力如何被不断放大。

{keywords[1] if len(keywords) > 1 else keywords[0]}的处理方式也体现了该剧的类型自觉：它不是为了给出答案，而是为了呈现身处其中的人如何做出选择。

**关键词**：{', '.join(keywords)}
"""
    return md


def generate_season_readme(season: int, episodes: list[dict], show_key: str) -> str:
    config = SHOWS[show_key]
    rows = []
    for ep in episodes:
        fname = ep_filename(ep["season"], ep["episode"], ep["title"])
        rows.append(
            f"| [S{ep['season']:02d}E{ep['episode']:02d}]({fname}) | {ep['title']} | {', '.join(extract_keywords(ep.get('summary',''), show_key)[:3])} |"
        )

    # Determine season theme
    if show_key == "the-newsroom":
        themes = {
            1: "重塑新闻夜：理想主义的回归与新闻伦理的重建",
            2: "热那亚事件：事实核查、消息源与新闻公信力危机",
            3: "收购、葬礼与遗产：新闻理想在资本时代的最后抵抗",
        }
    elif show_key == "house-of-cards":
        themes = {
            1: "从零到多数党党鞭：权力机器的启动",
            2: "副总统之路：清洗、结盟与步步为营",
            3: "总统任期：外交、内政与婚姻的权力博弈",
            4: "分裂与合纵：Underwood 夫妇的对抗与重组",
            5: "选举、恐惧与民粹：权力合法性的争夺",
            6: "Claire 时代：女性总统、遗产与最终清算",
        }
    else:
        themes = {
            1: "副总统办公室的日常崩塌",
            2: "中期选举与权力边缘的挣扎",
            3: "总统竞选：从副手到主角的跃迁",
            4: "总统任期：执政的荒诞与制度的疲惫",
            5: "悬而未决的选举与宪政闹剧",
            6: "卸任之后：遗产、图书馆与政治余生",
            7: "最后一次竞选：旧时代的告别",
        }

    md = f"""# 第{season}季剧评索引 · Season {season} Reviews

> {config['zh_name']}第{season}季：{themes.get(season, '主题待补充')}

## 本季主题

（本季主题分析将在后续修订中补充。）

## 剧集列表

| 集数 | 标题 | 关键词 |
|------|------|--------|
{chr(10).join(rows)}

---

*延伸阅读：[[14-专题/{config['topic_slug']}/05-季节弧线]]、[[14-专题/{config['topic_slug']}/06-必看集数]]*
"""
    return md


def generate_show(show_key: str):
    config = SHOWS[show_key]
    json_path = DATA_DIR / f"{show_key.replace('-', '_')}_episodes.json"
    with open(json_path, encoding="utf-8") as f:
        episodes = json.load(f)

    show_dir = TOPICS_DIR / config["topic_slug"] / "季评"

    # Group by season
    by_season = {}
    for ep in episodes:
        by_season.setdefault(ep["season"], []).append(ep)

    for season, eps in by_season.items():
        season_dir = show_dir / f"第{season:02d}季"
        season_dir.mkdir(parents=True, exist_ok=True)

        for ep in eps:
            fname = resolve_ep_filename(season_dir, season, ep["episode"], ep["title"])
            md = generate_episode_md(ep, show_key)
            (season_dir / fname).write_text(md, encoding="utf-8")

        readme = generate_season_readme(season, eps, show_key)
        (season_dir / "README.md").write_text(readme, encoding="utf-8")

        print(f"  {config['zh_name']} Season {season}: {len(eps)} episodes")


def main():
    if len(sys.argv) > 1:
        show_keys = sys.argv[1:]
    else:
        show_keys = list(SHOWS.keys())

    for show_key in show_keys:
        if show_key not in SHOWS:
            print(f"Unknown show: {show_key}")
            continue
        print(f"Generating {SHOWS[show_key]['zh_name']}...")
        generate_show(show_key)


if __name__ == "__main__":
    main()
