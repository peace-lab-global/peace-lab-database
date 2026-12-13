#!/usr/bin/env python3
"""Generate film info cards from a data dictionary."""

import os
import re

# Output directory
OUTPUT_DIR = 'film-cards'
os.makedirs(OUTPUT_DIR, exist_ok=True)


def slugify(title):
    """Convert Chinese/English title to URL-friendly slug."""
    # For English titles, lowercase and replace spaces with hyphens
    # For Chinese titles, use pinyin or keep as-is if no English available
    # Here we use a simple approach: if title has English in parentheses, use that
    m = re.search(r'([A-Za-z0-9\s\-:]+)', title)
    if m and len(m.group(1).strip()) > 2:
        slug = m.group(1).strip().lower().replace(' ', '-')
        # Remove special chars
        slug = re.sub(r'[^a-z0-9\-]', '', slug)
        return slug[:60]
    # Fallback: use a hash of the Chinese title
    import hashlib
    h = hashlib.md5(title.encode('utf-8')).hexdigest()[:8]
    return f"film-{h}"


def generate_card(film_data):
    """Generate a markdown info card for a film."""
    cn = film_data.get('cn', '')
    en = film_data.get('en', '')
    year = film_data.get('year', '')
    director = film_data.get('director', '')
    country = film_data.get('country', '')
    genre = film_data.get('genre', '')
    runtime = film_data.get('runtime', '')
    douban = film_data.get('douban', '')
    imdb = film_data.get('imdb', '')
    synopsis = film_data.get('synopsis', '')
    viewing_guide = film_data.get('viewing_guide', '')
    platforms = film_data.get('platforms', [])
    related = film_data.get('related', [])
    sources = film_data.get('sources', [])
    
    # Build platform table
    platform_lines = []
    for p in platforms:
        status = p.get('status', '❌')
        note = p.get('note', '')
        platform_lines.append(f"| {p['name']} | {status} | {note} |")
    
    platform_table = "\n".join(platform_lines) if platform_lines else "| 暂无信息 | ❓ | 待补充 |"
    
    # Build related list
    related_list = "\n".join(f"- {r}" for r in related) if related else "- 待补充"
    
    # Build sources list
    sources_list = "\n".join(f"- `{s}`" for s in sources) if sources else "- 项目内提及"
    
    card = f"""# 《{cn}》 *{en}* ({year})

## 基本信息

| 项目 | 内容 |
|------|------|
| 中文名 | 《{cn}》 |
| 英文名 | {en} |
| 年份 | {year} |
| 导演 | {director} |
| 国家/地区 | {country} |
| 类型 | {genre} |
| 片长 | {runtime} |
| 豆瓣评分 | {douban} |
| IMDB评分 | {imdb} |

## 剧情简介

{synopsis}

## 主题与孤独感分析

{film_data.get('theme_analysis', '待补充')}

## 观影指导

{viewing_guide}

## 观看地址

| 平台 | 状态 | 备注 |
|------|------|------|
{platform_table}

> **图例**: ✅ 国内正版可观看 | ⚠️ 仅有用户上传/片段 | ❌ 暂无国内正版 | 🌐 海外流媒体

## 相关推荐

{related_list}

## 来源

{sources_list}

---

*信息卡生成时间: 2026年4月*  
*数据仅供参考，平台 availability 可能随时变动*
"""
    return card


def save_card(film_data):
    """Save a film card to disk."""
    slug = film_data.get('slug', '')
    if not slug:
        slug = slugify(film_data.get('en', '') or film_data.get('cn', ''))
    
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    card = generate_card(film_data)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(card)
    
    print(f"  Generated: {filepath}")
    return filepath


if __name__ == '__main__':
    # This script is designed to be imported and called with data
    print("Generate film cards by importing save_card() or generate_card()")
