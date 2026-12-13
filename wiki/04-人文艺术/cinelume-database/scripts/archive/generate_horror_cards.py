#!/usr/bin/env python3
"""Generate film cards from the existing horror watch list."""

import os
import re
import importlib.util

# Load the generate_film_cards module
spec = importlib.util.spec_from_file_location("generate_film_cards", "generate_film_cards.py")
gfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gfc)

# Read the horror list
with open('电影清单/恐怖电影推荐/适合孤独者的恐怖电影推荐.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Parse each film entry
# Pattern: ### N. 《Chinese》 *English* (Year)
# followed by bullet points

film_blocks = re.findall(
    r'### \d+\. 《([^》]+)》\*([^*]+)\* \((\d{4})\)(.*?)(?=### \d+\.|## |$)',
    content,
    re.DOTALL
)

print(f"Found {len(film_blocks)} films in horror list")

for cn, en, year, block in film_blocks:
    cn = cn.strip()
    en = en.strip()
    year = year.strip()
    block = block.strip()
    
    # Extract fields from block
    director = ""
    country = ""
    douban = ""
    reason = ""
    guide = ""
    platforms = []
    
    for line in block.split('\n'):
        line = line.strip()
        if line.startswith('- **导演**:'):
            director = line.split(':', 1)[1].strip()
        elif line.startswith('- **国家**:'):
            country = line.split(':', 1)[1].strip()
        elif line.startswith('- **豆瓣评分**:'):
            douban = line.split(':', 1)[1].strip()
        elif line.startswith('- **推荐理由**:'):
            reason = line.split(':', 1)[1].strip()
        elif line.startswith('- **观影指导**:'):
            guide = line.split(':', 1)[1].strip()
    
    # Generate slug
    slug = en.lower().replace(' ', '-').replace(':', '').replace(',', '').replace('.', '')[:50]
    slug = re.sub(r'[^a-z0-9\-]', '', slug)
    if not slug:
        slug = f"film-{hash(cn) % 10000}"
    
    # Build platform info from the watch table in the file
    # For now, use generic based on what's in the horror list
    platform_data = []
    # The horror list has a detailed watch address section
    # We'll extract it later; for now create basic structure
    
    film_data = {
        'cn': cn,
        'en': en,
        'year': year,
        'director': director,
        'country': country,
        'genre': '恐怖 / 惊悚',
        'runtime': '待补充',
        'douban': douban,
        'imdb': '待补充',
        'synopsis': reason or '待补充',
        'theme_analysis': '本片出现在「适合孤独者的恐怖电影推荐」清单中，以孤独、孤立和心理恐惧为核心主题。',
        'viewing_guide': guide or '待补充',
        'platforms': platform_data,
        'related': ['闪灵', '异形', '遗传厄运'],
        'sources': ['电影清单/恐怖电影推荐/适合孤独者的恐怖电影推荐.md'],
        'slug': slug,
    }
    
    gfc.save_card(film_data)

print(f"\nDone! Generated {len(film_blocks)} horror film cards.")
