#!/usr/bin/env python3
"""Generate film cards for analysis files (10-影评/ primary subjects)."""

import os
import re
import importlib.util

spec = importlib.util.spec_from_file_location("generate_film_cards", "generate_film_cards.py")
gfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gfc)

analysis_dir = '10-影评'
files = sorted([f for f in os.listdir(analysis_dir) if f.endswith('.md')])

SKIP = {'overview', 'fundamentals', 'advanced-theory', 'practical-skills',
        'industry-standards', 'case-studies', 'classic-works',
        'contemporary-trends', 'taboo-cinema'}

H1_RE = re.compile(r'^#\s+(.+)$', re.MULTILINE)
CHINESE_TITLE_RE = re.compile(r'《([^》]+)》')

# Already generated from horror list
already_generated = {
    'the-shining', 'alien', 'gravity', 'ringu', 'ju-on-the-grudge',
    'kairo--pulse', 'the-witch-a-new-england-folktale', 'hereditary',
    'the-skeleton-key', 'the-descent', 'alien-isolation', 'a-quiet-place',
    'the-conjuring', 'insidious', 'annabelle', 'paranormal-activity',
    'arrival', 'moon', 'ex-machina', 'annihilation', 'the-blair-witch-project',
    'noroi-the-curse', 'talk-to-me'
}

# Mapping from filename slug to known metadata
# This will be populated as we process files

for f in files:
    base = f[:-3]
    parts = base.split('-')
    if any(p in SKIP for p in parts):
        continue
    
    # Extract English slug from filename
    eng_parts = [p for p in parts if not p.isdigit() and p not in {'analysis', 'the'}]
    slug = '-'.join(eng_parts)
    if slug in already_generated:
        print(f"  Skip (already generated): {slug}")
        continue
    
    # Read file for H1
    filepath = os.path.join(analysis_dir, f)
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read(2000)
    
    m = H1_RE.search(content)
    cn_title = ""
    if m:
        h1 = m.group(1)
        tm = CHINESE_TITLE_RE.search(h1)
        if tm:
            cn_title = tm.group(1)
    
    if not cn_title:
        cn_title = slug.replace('-', ' ').title()
    
    # Try to infer English title from filename
    en_title = slug.replace('-', ' ').title()
    
    # Special cases
    special_cases = {
        'godfather': ('教父', 'The Godfather'),
        'breaking-bad': ('绝命毒师', 'Breaking Bad'),
        'walking-dead': ('行尸走肉', 'The Walking Dead'),
        'midnight-mass': ('午夜弥撒', 'Midnight Mass'),
        'buffy': ('吸血鬼猎人巴菲', 'Buffy the Vampire Slayer'),
        'birds': ('群鸟', 'The Birds'),
        'dont-breathe': ('屏住呼吸', 'Don\'t Breathe'),
        'insidious': ('潜伏', 'Insidious'),
        'saw': ('电锯惊魂', 'Saw'),
        'ring': ('午夜凶铃', 'Ringu'),
        'better-call-saul': ('风骚律师', 'Better Call Saul'),
        'nosferatu': ('诺斯费拉图', 'Nosferatu'),
        'jaws': ('大白鲨', 'Jaws'),
        'childs-play': ('鬼娃回魂', 'Child\'s Play'),
        'devils-rejects': ('千尸屋', 'The Devil\'s Rejects'),
        'sinister': ('险恶', 'Sinister'),
        'it-follows': ('它在身后', 'It Follows'),
        'invisible-man': ('隐形人', 'The Invisible Man'),
        'x-and-pearl': ('X', 'X / Pearl'),
        'twilight-zone': ('阴阳魔界', 'The Twilight Zone'),
        'friends': ('老友记', 'Friends'),
        'haunting-of-hill-house': ('鬼庄园', 'The Haunting of Hill House'),
        'last-of-us': ('最后生还者', 'The Last of Us'),
        'family-guy': ('恶搞之家', 'Family Guy'),
        'simpsons': ('辛普森一家', 'The Simpsons'),
        'sopranos': ('黑道家族', 'The Sopranos'),
        'wire': ('火线', 'The Wire'),
        'six-feet-under': ('六尺之下', 'Six Feet Under'),
        'mad-men': ('广告狂人', 'Mad Men'),
        'twin-peaks': ('双峰', 'Twin Peaks'),
        'lost': ('迷失', 'Lost'),
        'game-of-thrones': ('权力的游戏', 'Game of Thrones'),
        'true-detective': ('真探', 'True Detective'),
        'succession': ('继承之战', 'Succession'),
        'seinfeld': ('宋飞正传', 'Seinfeld'),
        'office': ('办公室', 'The Office'),
        'arrested-development': ('发展受阻', 'Arrested Development'),
        'x-files': ('X档案', 'The X-Files'),
        'westworld': ('西部世界', 'Westworld'),
        'downton-abbey': ('唐顿庄园', 'Downton Abbey'),
        'sherlock': ('神探夏洛克', 'Sherlock'),
        'black-mirror': ('黑镜', 'Black Mirror'),
        'inside-no9': ('9号秘事', 'Inside No. 9'),
        'peaky-blinders': ('浴血黑帮', 'Peaky Blinders'),
        'crown': ('王冠', 'The Crown'),
        'doctor-who': ('神秘博士', 'Doctor Who'),
        'fleabag': ('弗利袋', 'Fleabag'),
        'dark': ('暗黑', 'Dark'),
        'bridge': ('桥', 'The Bridge'),
        'killing-eve': ('杀死伊芙', 'Killing Eve'),
        'gomorrah': ('格莫拉', 'Gomorrah'),
        'money-heist': ('纸钞屋', 'Money Heist'),
        'chernobyl': ('切尔诺贝利', 'Chernobyl'),
        'skam': ('Skam', 'Skam'),
        'exorcist': ('驱魔人', 'The Exorcist'),
        'alien': ('异形', 'Alien'),
        'get-out': ('逃出绝命镇', 'Get Out'),
        'rosemarys-baby': ('罗斯玛丽的婴儿', 'Rosemary\'s Baby'),
        'halloween': ('万圣节', 'Halloween'),
        'suspiria': ('阴风阵阵', 'Suspiria'),
        'fly': ('变蝇人', 'The Fly'),
        'wailing': ('哭声', 'The Wailing'),
        'stranger-things': ('怪奇物语', 'Stranger Things'),
        'psycho': ('惊魂记', 'Psycho'),
        'conjuring': ('招魂', 'The Conjuring'),
        'witch': ('女巫', 'The Witch'),
        'midsommar': ('仲夏夜惊魂', 'Midsommar'),
        'hannibal': ('汉尼拔', 'Hannibal'),
        'texas-chain-saw-massacre': ('德州电锯杀人狂', 'The Texas Chain Saw Massacre'),
        'night-of-living-dead': ('活死人之夜', 'Night of the Living Dead'),
        'scream': ('惊声尖叫', 'Scream'),
        'babadook': ('鬼书', 'The Babadook'),
        'silence-of-lambs': ('沉默的羔羊', 'The Silence of the Lambs'),
        'pans-labyrinth': ('潘神的迷宫', 'Pan\'s Labyrinth'),
        'quiet-place': ('寂静之地', 'A Quiet Place'),
        'us': ('我们', 'Us'),
        'nightmare-on-elm-street': ('猛鬼街', 'A Nightmare on Elm Street'),
        'cloverfield': ('科洛弗档案', 'Cloverfield'),
        'evil-dead': ('鬼玩人', 'The Evil Dead'),
        'friday-13th': ('十三号星期五', 'Friday the 13th'),
        'mist': ('迷雾', 'The Mist'),
        'it': ('小丑回魂', 'It'),
        'frankenstein': ('弗兰肯斯坦', 'Frankenstein'),
        'sixth-sense': ('第六感', 'The Sixth Sense'),
        'others': ('小岛惊魂', 'The Others'),
        'carrie': ('魔女嘉莉', 'Carrie'),
        'lighthouse': ('灯塔', 'The Lighthouse'),
        'american-horror-story': ('美国恐怖故事', 'American Horror Story'),
    }
    
    if slug in special_cases:
        cn_title, en_title = special_cases[slug]
    
    film_data = {
        'cn': cn_title,
        'en': en_title,
        'year': '待补充',
        'director': '待补充',
        'country': '待补充',
        'genre': '待补充',
        'runtime': '待补充',
        'douban': '待补充',
        'imdb': '待补充',
        'synopsis': '待补充',
        'theme_analysis': '本片为项目中的核心分析对象，详见 `10-影评/' + f + '`。',
        'viewing_guide': '## 最佳环境\n待补充\n\n## 心理准备\n待补充\n\n## 注意细节\n待补充',
        'platforms': [],
        'related': ['待补充'],
        'sources': ['10-影评/' + f],
        'slug': slug,
    }
    
    gfc.save_card(film_data)

print("\nDone generating analysis film cards!")
