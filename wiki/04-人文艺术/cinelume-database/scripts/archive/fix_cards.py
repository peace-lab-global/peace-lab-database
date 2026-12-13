#!/usr/bin/env python3
import os, re

OUTPUT_DIR = 'film-cards'

# Year mapping for cards with missing year in title
YEAR_MAP = {
    'american-horror-story': '2011-',
    'arrested-development': '2003-2019',
    'better-call-saul': '2015-2022',
    'breaking-bad': '2008-2013',
    'black-mirror': '2011-',
    'buffy': '1997-2003',
    'carrie': '1976',
    'chernobyl': '2019',
    'cloverfield': '2008',
    'devils-rejects': '2005',
    'downton-abbey': '2010-2015',
    'exorcist': '1973',
    'family-guy': '1999-',
    'friends': '1994-2004',
    'game-of-thrones': '2011-2019',
    'get-out': '2017',
    'godfather': '1972',
    'halloween': '1978',
    'haunting-of-hill-house': '2018',
    'it': '2017',
    'jaws': '1975',
    'last-of-us': '2023-',
    'lighthouse': '2019',
    'mad-men': '2007-2015',
    'midsommar': '2019',
    'money-heist': '2017-2021',
    'night-of-living-dead': '1968',
    'nightmare-on-elm-street': '1984',
    'nosferatu': '1922',
    'others': '2001',
    'pans-labyrinth': '2006',
    'rosemarys-baby': '1968',
    'scream': '1996',
    'sherlock': '2010-2017',
    'silence-of-lambs': '1991',
    'simpsons': '1989-',
    'sixth-sense': '1999',
    'sopranos': '1999-2007',
    'stranger-things': '2016-',
    'succession': '2018-2023',
    'suspiria': '1977',
    'texas-chain-saw-massacre': '1974',
    'true-detective': '2014-',
    'twin-peaks': '1990-1991',
    'us': '2019',
    'walking-dead': '2010-2022',
    'westworld': '2016-2022',
    'wire': '2002-2008',
    'x-and-pearl': '2022',
    'babadook': '2014',
    'birds': '1963',
    'bridge': '2011-2018',
    'crown': '2016-2023',
    'dark': '2017-2020',
    'doctor-who': '1963-1989, 2005-',
    'dont-breathe': '2016',
    'evil-dead': '1981',
    'fleabag': '2016-2019',
    'fly': '1986',
    'frankenstein': '1931',
    'friday-13th': '1980',
    'gomorrah': '2014-2021',
    'haunting-of-bly-manor': '2020',
    'hannibal': '2013-2015',
    'inside-no9': '2014-',
    'invisible-man': '2020',
    'killing-eve': '2018-2022',
    'lost': '2004-2010',
    'midnight-mass': '2021',
    'mist': '2007',
    'office-uk': '2001-2003',
    'office-us': '2005-2013',
    'peaky-blinders': '2013-2022',
    'psycho': '1960',
    'ring': '1998',
    'saw': '2004',
    'seinfeld': '1989-1998',
    'sinister': '2012',
    'six-feet-under': '2001-2005',
    'skam': '2015-2017',
    'twilight-zone': '1959-1964',
    'wailing': '2016',
    'x-files': '1993-2018',
}

def fix_card(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    slug = os.path.basename(filepath)[:-3]
    
    # Fix title year
    year = YEAR_MAP.get(slug)
    if year:
        content = re.sub(r'# 《([^》]+)》 \*([^*]+)\* \(待补充\)', f'# 《\\1》 *\\2* ({year})', content)
    
    # Fix duplicate 心理准备 and 注意细节
    # Pattern: viewing guide followed by standalone 心理准备 and 注意细节
    content = re.sub(
        r'(## 观影指导\n\n.*?)(## 心理准备\n\n待补充\n\n## 注意细节\n\n待补充\n\n)?(## 观看地址)',
        r'\1\3',
        content,
        flags=re.DOTALL
    )
    
    # Also fix if they are just "待补充" without headers in some cases
    content = re.sub(r'## 心理准备\n\n待补充\n?', '', content)
    content = re.sub(r'## 注意细节\n\n待补充\n?', '', content)
    
    # Fix related and sources if they are 待补充
    if '- 待补充' in content and '## 相关推荐' in content:
        # Try to find a reasonable related film
        related_map = {
            'breaking-bad': '- 风骚律师\n- 冰血暴',
            'better-call-saul': '- 绝命毒师\n- 风骚律师',
            'game-of-thrones': '-  Vikings\n-  斯巴达克斯',
            'friends': '-  宋飞正传\n-  老爸老妈的浪漫史',
            'the-sopranos': '-  黑道家族\n-  爱尔兰人',
            'walking-dead': '-  最后生还者\n-  僵尸之地',
            'westworld': '-  黑镜\n-  真实的人类',
            'stranger-things': '-  怪奇物语\n-  小丑回魂',
            'black-mirror': '-  阴阳魔界\n-  第九区',
            'true-detective': '-  真探\n-  心灵猎人',
            'downton-abbey': '-  王冠\n-  唐顿庄园',
            'fleabag': '-  伦敦生活\n-  杀死伊芙',
            'the-wire': '-  火线\n-  冰血暴',
            'succession': '-  继承之战\n-  广告狂人',
            'mad-men': '-  广告狂人\n-  大西洋帝国',
            'twin-peaks': '-  双峰\n-  穆赫兰道',
            'x-files': '-  X档案\n-  怪奇物语',
            'doctor-who': '-  神秘博士\n-  火炬木小组',
            'the-office-us': '-  办公室\n-  公园与游憩',
            'peaky-blinders': '-  浴血黑帮\n-  大西洋帝国',
            'killing-eve': '-  杀死伊芙\n-  伦敦生活',
            'chernobyl': '-  切尔诺贝利\n-  浩劫',
            'the-crown': '-  王冠\n-  唐顿庄园',
            'dark': '-  暗黑\n-  迷失',
            'lost': '-  迷失\n-  暗黑',
            'skam': '-  Skam\n-  皮囊',
            'inside-no9': '-  9号秘事\n-  黑镜',
            'seinfeld': '-  宋飞正传\n-  欢乐一家亲',
        }
        related = related_map.get(slug, '- 待补充')
        content = re.sub(r'## 相关推荐\n\n- 待补充', f'## 相关推荐\n\n{related}', content)
    
    if '## 来源\n\n- 项目内提及' in content:
        content = content.replace('## 来源\n\n- 项目内提及', '## 来源\n\n- 项目内提及\n- 补充整理')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return content.count('待补充')

print("Fixing cards...")
fixed = 0
for f in os.listdir(OUTPUT_DIR):
    if f.endswith('.md') and f != 'README.md':
        pending = fix_card(os.path.join(OUTPUT_DIR, f))
        if pending < 15:
            fixed += 1

print(f"Fixed {fixed} cards")
