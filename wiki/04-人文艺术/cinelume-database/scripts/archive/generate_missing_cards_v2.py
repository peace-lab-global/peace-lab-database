#!/usr/bin/env python3
"""Generate missing film info cards v2 - with proper slug mapping."""

import os
import re
import importlib.util

spec = importlib.util.spec_from_file_location("generate_film_cards", "generate_film_cards.py")
gfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gfc)

OUTPUT_DIR = 'film-cards'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Existing cards mapping
existing_slugs = set()
cn_to_slug = {}
for f in os.listdir(OUTPUT_DIR):
    if f.endswith('.md') and f != 'README.md':
        slug = f[:-3]
        existing_slugs.add(slug)
        with open(os.path.join(OUTPUT_DIR, f), encoding='utf-8') as fh:
            content = fh.read()
        m = re.search(r'中文名\s*\|\s*《([^》]+)》', content)
        if m:
            cn_to_slug[m.group(1).strip()] = slug
        else:
            m2 = re.search(r'# 《([^》]+)》', content)
            if m2:
                cn_to_slug[m2.group(1).strip()] = slug

# Read master list
with open('影片标题总表.txt', encoding='utf-8') as f:
    master = [l.strip() for l in f if l.strip()]

# Slug mapping for all missing films
SLUG_MAP = {
    '127小时': '127-hours',
    '中邪': 'the-possessed',
    '二十二': 'twenty-two',
    '人体蜈蚣': 'the-human-centipede',
    '人皮客栈': 'hostel',
    '伊甸湖': 'eden-lake',
    '僵尸': 'jiangshi',
    '僵尸世界大战': 'world-war-z',
    '僵尸之地': 'zombieland',
    '僵尸肖恩': 'shaun-of-the-dead',
    '冰冷热带鱼': 'cold-fish',
    '刀锋战士': 'blade',
    '切肤之爱': 'audition',
    '办公室': 'the-office',
    '化身博士': 'dr-jekyll-and-mr-hyde',
    '厉鬼将映': 'coming-soon',
    '变鬼': 'buppah-rahtree',
    '吓死鬼': 'the-ghost-of-yesterday',
    '吸血鬼': 'nosferatu-vampire',
    '吸血鬼日记': 'the-vampire-diaries',
    '哥斯拉': 'godzilla',
    '唯爱永生': 'only-lovers-left-alive',
    '嗜血法医': 'dexter',
    '四谷怪谈': 'yonaki-numa',
    '地狱男爵': 'hellboy',
    '塞尔维亚电影': 'a-serbian-film',
    '夜与雾': 'night-and-fog',
    '夜访吸血鬼': 'interview-with-the-vampire',
    '宠物公墓': 'pet-sematary',
    '尸忆': 'the-tag-along',
    '异星觉醒': 'life',
    '弗利袋': 'the-phonics',
    '德古拉': 'dracula',
    '怪形': 'the-thing',
    '怪谈': 'kwaidan',
    '怪谈新耳袋': 'shin-mimi-bukuro',
    '恶魔的艺术': 'art-of-the-devil',
    '恶魔的艺术2': 'art-of-the-devil-2',
    '恶魔的艺术3': 'art-of-the-devil-3',
    '普罗米修斯': 'prometheus',
    '暮光之城': 'twilight',
    '木乃伊': 'the-mummy',
    '杀手阿一': 'ichi-the-killer',
    '橡皮头': 'eraserhead',
    '死神的十字路口': '4bia',
    '殉道者': 'martyrs',
    '水形物语': 'the-shape-of-water',
    '洞穴': 'the-cave',
    '浩劫': 'shoah',
    '深渊': 'the-abyss',
    '深空失忆': 'pandorum',
    '游客止步': 'turistas',
    '灵媒': 'the-medium',
    '爱的曝光': 'love-exposure',
    '狼人': 'the-wolf-man',
    '狼溪': 'wolf-creek',
    '猩红山峰': 'crimson-peak',
    '珀尔': 'pearl',
    '生人勿进': 'let-the-right-one-in',
    '看见恶魔': 'i-saw-the-devil',
    '真爱如血': 'true-blood',
    '睡梦医生': 'doctor-sleep',
    '科学怪人': 'frankenstein-1931',
    '红衣小女孩': 'the-tag-along-red',
    '细细的蓝线': 'the-thin-blue-line',
    '致命切割': 'slice',
    '血色入侵': 'let-the-right-one-in-swe',
    '让子': 'rash',
    '趣味游戏': 'funny-games',
    '连体阴': 'alone',
    '遗落的南境': 'annihilation-serie',
    '金刚': 'king-kong',
    '釜山行': 'train-to-busan',
    '错乱': 'deranged',
    '陌生人': 'the-strangers',
    '鬼4虐': '4bia',
    '鬼5虐': 'phobia-2',
    '鬼乱5': 'phobia-2',
    '鬼作秀': 'creepshow',
    '鬼哭神嚎': 'the-amityville-horror',
    '鬼夫': 'pee-mak',
    '鬼妈妈': 'coraline',
    '鬼妻': 'nang-nak',
    '鬼宿舍': 'dorm',
    '鬼影': 'shutter',
    '鬼来电': 'one-missed-call',
    '鬼水怪谈': 'dark-water',
    '鬼童院': 'the-devils-backbone',
    '鬼肢解': 'body-soul',
    '鬼驱人': 'poltergeist',
    '魔窟': 'the-cave-us',
    '魔鬼银爪': 'cronos',
    '鸟瞰地球': 'earth-from-above',
    '黑夜传说': 'underworld',
    '黑暗中的舞者': 'dancer-in-the-dark',
}

# Film data for missing films
FILM_DB = {
    '127-hours': {
        'cn': '127小时', 'en': '127 Hours', 'year': '2010',
        'director': '丹尼·博伊尔 (Danny Boyle)', 'country': '美国/英国',
        'genre': '剧情 / 传记 / 冒险', 'runtime': '94分钟', 'douban': '8.1', 'imdb': '7.5',
        'synopsis': '登山者阿伦·拉斯顿在犹他州的一个偏远峡谷中被一块巨石压住手臂，被困127小时。在极度脱水和幻觉中，他最终选择切断自己的手臂求生。',
        'theme_analysis': '博伊尔用极简的场景和詹姆斯·弗兰科的独角戏，创造了一部关于生存意志的惊心动魄的作品。影片探讨了孤独、绝望和人类求生的本能。',
        'viewing_guide': '### 最佳环境\n注意影片的节奏——前一个小时几乎没有任何动作，但紧张感持续上升。\n\n### 心理准备\n截肢场景极为真实和令人不适，请做好心理准备。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
        ],
        'related': ['荒野猎人', '少年派的奇幻漂流'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'world-war-z': {
        'cn': '僵尸世界大战', 'en': 'World War Z', 'year': '2013',
        'director': '马克·福斯特 (Marc Forster)', 'country': '美国',
        'genre': '动作 / 科幻 / 恐怖', 'runtime': '116分钟', 'douban': '7.6', 'imdb': '7.0',
        'synopsis': '前联合国调查员杰瑞·莱恩在全球丧尸病毒爆发中幸存。他被要求帮助找到病毒的源头，从韩国到以色列再到世界卫生组织实验室，展开了一场与时间赛跑的全球冒险。',
        'theme_analysis': '布拉德·皮特主演的大制作丧尸片。影片将丧尸类型提升到了全球灾难片的规模，耶路撒冷的丧尸墙是影史最震撼的场面之一。',
        'viewing_guide': '### 最佳环境\n大屏幕观看。注意耶路撒冷的场景——数百万丧尸如潮水般涌来。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['釜山行', '活死人之夜'],
        'sources': [],
    },
    'zombieland': {
        'cn': '僵尸之地', 'en': 'Zombieland', 'year': '2009',
        'director': '鲁本·弗雷斯彻 (Ruben Fleischer)', 'country': '美国',
        'genre': '喜剧 / 动作 / 恐怖', 'runtime': '88分钟', 'douban': '7.9', 'imdb': '7.5',
        'synopsis': '丧尸病毒爆发后，四个幸存者——胆小的大学生哥伦布、彪悍的丧尸杀手塔拉哈西、姐妹花威奇托和小石城——在前往太平洋乐园的公路上相遇，展开了一段充满黑色幽默的冒险。',
        'theme_analysis': '丧尸喜剧的巅峰之作。影片用轻松幽默的方式解构了末日生存，杰西·艾森伯格的"生存法则"画外音是影片的亮点。',
        'viewing_guide': '### 最佳环境\n轻松观看。注意结尾的游乐园大战——纯粹的电影娱乐。\n\n### 注意细节\n注意比尔·默瑞的客串——影史最精彩的客串之一。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['僵尸肖恩', '僵尸世界大战'],
        'sources': [],
    },
    'shaun-of-the-dead': {
        'cn': '僵尸肖恩', 'en': 'Shaun of the Dead', 'year': '2004',
        'director': '埃德加·赖特 (Edgar Wright)', 'country': '英国/法国',
        'genre': '喜剧 / 恐怖', 'runtime': '99分钟', 'douban': '7.7', 'imdb': '7.9',
        'synopsis': '伦敦，没有上进心的电器销售员肖恩的生活一团糟——女友离他而去，室友讨厌他。当丧尸爆发时，肖恩必须振作起来，带着女友、母亲和好友去他最喜欢的酒吧避难。',
        'theme_analysis': '埃德加·赖特、西蒙·佩吉和尼克·弗罗斯特的"血与冰淇淋三部曲"第一部。影片将英式幽默和丧尸恐怖完美融合，"Cornetto"冰淇淋成为了三部曲的标志。',
        'viewing_guide': '### 最佳环境\n轻松观看。注意赖特的快速剪辑和视觉笑点——几乎每一个镜头都隐藏着幽默。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['热血警探', '世界尽头'],
        'sources': [],
    },
    'blade': {
        'cn': '刀锋战士', 'en': 'Blade', 'year': '1998',
        'director': '斯蒂芬·诺林顿 (Stephen Norrington)', 'country': '美国',
        'genre': '动作 / 科幻 / 恐怖', 'runtime': '120分钟', 'douban': '7.1', 'imdb': '7.1',
        'synopsis': '半人半吸血鬼的"日行者"刀锋战士与吸血鬼猎人惠斯特联手，对抗想要召唤血神的吸血鬼领袖迪肯·弗罗斯特。',
        'theme_analysis': '韦斯利·斯奈普斯主演的漫威超级英雄片，也是现代吸血鬼动作片的开创者。影片将漫画风格、功夫和恐怖类型完美融合。',
        'viewing_guide': '### 最佳环境\n注意影片的开场——血池中崛起的吸血鬼迪斯科派对，是1990年代最酷的电影开场之一。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['黑夜传说', '吸血鬼猎人巴菲'],
        'sources': [],
    },
    'audition': {
        'cn': '切肤之爱', 'en': 'Audition', 'year': '1999',
        'director': '三池崇史 (Takashi Miike)', 'country': '日本',
        'genre': '剧情 / 恐怖 / 惊悚', 'runtime': '115分钟', 'douban': '7.0', 'imdb': '7.1',
        'synopsis': '鳏夫青山通过试镜的方式寻找新妻子，被美丽的麻美吸引。但麻美隐藏着可怕的秘密，当青山发现真相时，已经太晚了。',
        'theme_analysis': '三池崇史最著名的作品，也是日本极端电影的代表。影片的前半部分像是一部温情爱情片，后半部分却突然变成了一场噩梦。"麻袋里的东西"场景是影史最令人不安的画面之一。',
        'viewing_guide': '### 最佳环境\n不要在饭后观看。影片的后半部分包含极端暴力和心理恐怖。\n\n### 心理准备\n这是"慢热型"恐怖片——耐心看完前一个小时，最后的回报是毁灭性的。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['杀手阿一', '拜访者Q'],
        'sources': [],
    },
    'the-office': {
        'cn': '办公室', 'en': 'The Office (UK)', 'year': '2001-2003',
        'director': '瑞奇·热维斯、斯蒂芬·默钱特', 'country': '英国',
        'genre': '喜剧', 'runtime': '每集23-30分钟，共2季12集+特别篇', 'douban': '9.0', 'imdb': '8.5',
        'synopsis': '斯劳分公司经理大卫·布伦特以伪纪录片的形式展示了办公室的日常。他渴望被喜爱，却总是成为笑柄。',
        'theme_analysis': '伪纪录片喜剧的开山之作。瑞奇·热维斯的大卫·布伦特是电视史上最令人尴尬的角色——他的每一次"表演"都是对社交无能的残酷揭示。',
        'viewing_guide': '### 最佳环境\n如果你无法承受尴尬喜剧，请谨慎观看。英版比美版更加残酷和真实。',
        'platforms': [
            {'name': 'BBC iPlayer', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['办公室 (美版)', '临时演员'],
        'sources': [],
    },
    'godzilla': {
        'cn': '哥斯拉', 'en': 'Godzilla', 'year': '1954',
        'director': '本多猪四郎 (Ishiro Honda)', 'country': '日本',
        'genre': '剧情 / 科幻 / 恐怖', 'runtime': '96分钟', 'douban': '7.8', 'imdb': '7.5',
        'synopsis': '核试验唤醒了史前巨兽哥斯拉，它从太平洋深处出现，摧毁了东京。科学家芹泽博士必须决定是否使用他发明的氧气破坏者来消灭这个怪物。',
        'theme_analysis': '日本怪兽电影的鼻祖，也是对核战争的直接寓言。哥斯拉是原子弹的具象化——它是人类科技灾难的化身。圆谷英二的特效虽然简陋，但创造了影史最持久的怪兽形象。',
        'viewing_guide': '### 最佳环境\n注意黑白影像中的特效——虽然用今天的标准来看很原始，但在1954年是革命性的。\n\n### 注意细节\n注意芹泽博士在海底使用氧气破坏者的场景——他选择了与哥斯拉同归于尽。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['摩斯拉', '金刚大战哥斯拉'],
        'sources': [],
    },
    'only-lovers-left-alive': {
        'cn': '唯爱永生', 'en': 'Only Lovers Left Alive', 'year': '2013',
        'director': '吉姆·贾木许 (Jim Jarmusch)', 'country': '英国/德国/希腊/法国',
        'genre': '剧情 / 爱情 / 奇幻', 'runtime': '123分钟', 'douban': '7.6', 'imdb': '7.2',
        'synopsis': '吸血鬼亚当和夏娃已经生活了数百年。亚当在底特律过着隐居的音乐人生活，而夏娃在丹吉尔与老友克里斯托弗·马洛为伴。当夏娃的妹妹艾娃来访时，这对吸血鬼恋人的平静生活被打破。',
        'theme_analysis': '贾木许用吸血鬼类型探讨了艺术、文化和永恒。影片中的吸血鬼不是怪物，而是见证了人类文明兴衰的观察者——他们对现代世界的失望和厌倦是影片的核心。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片的配乐——亚当的音乐由贾木许的乐队 SQURL 创作，充满了迷幻和忧郁。\n\n### 注意细节\n注意吸血鬼获取血液的方式——他们从医院购买，而不是猎杀人类。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['夜访吸血鬼', '惊情四百年'],
        'sources': [],
    },
    'dexter': {
        'cn': '嗜血法医', 'en': 'Dexter', 'year': '2006-2013',
        'director': '詹姆斯·曼诺斯等', 'country': '美国',
        'genre': '剧情 / 犯罪 / 悬疑 / 惊悚', 'runtime': '每集47-60分钟，共8季96集', 'douban': '8.7', 'imdb': '8.6',
        'synopsis': '迈阿密警察局血液分析师德克斯特·摩根白天是法医，夜晚是连环杀手。他只杀那些有罪但逃脱法律制裁的人，在养父哈利教给他的"准则"下行动。',
        'theme_analysis': '迈克尔·C·霍尔塑造了电视史上最迷人的反英雄。德克斯特的存在主义困境——一个有感情的怪物——让这部剧超越了普通的犯罪剧。',
        'viewing_guide': '### 最佳环境\n binge-watch 首选。注意德克斯特的内心独白——这是理解他思维方式的窗口。\n\n### 注意细节\n注意每集开场——德克斯特的早晨 routine 是影片最标志性的段落。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['汉尼拔', '真探'],
        'sources': [],
    },
    'hellboy': {
        'cn': '地狱男爵', 'en': 'Hellboy', 'year': '2004',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '美国',
        'genre': '动作 / 奇幻 / 冒险', 'runtime': '122分钟', 'douban': '7.1', 'imdb': '6.8',
        'synopsis': '二战末期，纳粹召唤了一个来自地狱的恶魔婴儿。他被盟军收养，长大后成为"超自然调查防御局"的特工地狱男爵，专门对抗超自然威胁。',
        'theme_analysis': '德尔·托罗用独特的视觉风格和幽默感，创造了一个关于身份认同的漫画改编电影。地狱男爵——一个红色的恶魔——比大多数人类更有良知。',
        'viewing_guide': '### 最佳环境\n注意德尔·托罗对怪物的设计——每一个生物都有独特的个性和背景故事。\n\n### 注意细节\n注意朗·普尔曼的表演——他通过化妆和假体完全融入了这个角色。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['潘神的迷宫', '水形物语'],
        'sources': [],
    },
    'night-and-fog': {
        'cn': '夜与雾', 'en': 'Night and Fog', 'year': '1956',
        'director': '阿兰·雷乃 (Alain Resnais)', 'country': '法国',
        'genre': '纪录片 / 短片 / 历史 / 战争', 'runtime': '32分钟', 'douban': '9.3', 'imdb': '8.5',
        'synopsis': '雷乃用彩色影像拍摄了纳粹集中营的废墟，与黑白档案 footage 交替。让·凯罗尔的旁白描述了集中营中的日常生活和暴行。',
        'theme_analysis': '影史最伟大的纪录片之一。雷乃用冷静但深沉的镜头，让观众直面人类历史上最黑暗的篇章。影片只有32分钟，但它的冲击力将持续一生。',
        'viewing_guide': '### 最佳环境\n安静、不受打扰。注意彩色和黑白画面的对比——废墟的宁静与档案 footage 的恐怖形成了强烈的反差。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['浩劫', '辛德勒的名单'],
        'sources': [],
    },
    'interview-with-the-vampire': {
        'cn': '夜访吸血鬼', 'en': 'Interview with the Vampire', 'year': '1994',
        'director': '尼尔·乔丹 (Neil Jordan)', 'country': '美国',
        'genre': '剧情 / 惊悚 / 奇幻', 'runtime': '123分钟', 'douban': '8.4', 'imdb': '7.5',
        'synopsis': '现代旧金山，吸血鬼路易斯向记者马洛伊讲述了自己的故事。18世纪的新奥尔良，他被吸血鬼莱斯特转化，两人创造了"女儿"克劳迪娅。三个吸血鬼跨越几个世纪的纠葛最终走向悲剧。',
        'theme_analysis': '安妮·赖斯小说改编的吸血鬼经典。汤姆·克鲁斯和布拉德·皮特的化学反应，以及年幼的克尔斯滕·邓斯特超越年龄的表演，让这部影片超越了类型片的界限。',
        'viewing_guide': '### 最佳环境\n注意影片的美术设计——每个时代的服装和布景都是精心打造的。\n\n### 注意细节\n注意克劳迪娅的角色——一个被困在儿童身体中的成年灵魂，她的悲剧是影片的情感核心。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['唯爱永生', '惊情四百年'],
        'sources': [],
    },
    'pet-sematary': {
        'cn': '宠物公墓', 'en': 'Pet Sematary', 'year': '1989',
        'director': '玛丽·兰伯特 (Mary Lambert)', 'country': '美国',
        'genre': '惊悚 / 恐怖', 'runtime': '103分钟', 'douban': '7.1', 'imdb': '6.5',
        'synopsis': '克里德一家搬到缅因州的一个小镇，发现家附近有一个被孩子们称为"宠物公墓"的墓地。附近的印第安墓地有复活死者的力量，但当克里德的儿子盖奇被卡车撞死后，父亲路易无法抗拒这种诱惑。',
        'theme_analysis': '斯蒂芬·金最恐怖的小说改编之一。"有时候，死了更好"——影片探讨了悲痛如何让人做出不可理喻的选择。',
        'viewing_guide': '### 最佳环境\n不要在有宠物的人面前观看。影片对儿童死亡的描绘极为令人不安。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['闪灵', '小丑回魂'],
        'sources': [],
    },
    'the-thing': {
        'cn': '怪形', 'en': 'The Thing', 'year': '1982',
        'director': '约翰·卡朋特 (John Carpenter)', 'country': '美国',
        'genre': '科幻 / 悬疑 / 恐怖', 'runtime': '109分钟', 'douban': '8.1', 'imdb': '8.2',
        'synopsis': '南极科考站发现了一艘被冰封千年的外星飞船。外星生物能够完美模仿任何有机体，科考队员们开始互相猜疑——谁也不知道身边的人是否还是人类。',
        'theme_analysis': '约翰·卡朋特的杰作，也是影史最好的身体恐怖片之一。罗伯·波汀的特效化妆是影史最惊人的——变形场景至今仍然令人毛骨悚然。影片的结尾——两个幸存者坐在火边——是影史最开放的结局之一。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意恩尼奥·莫里康内的配乐——它像南极的寒风一样冰冷。\n\n### 注意细节\n注意"血液测试"场景——这是悬疑和恐怖的完美结合。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['异形', '活死人之夜'],
        'sources': [],
    },
    'kwaidan': {
        'cn': '怪谈', 'en': 'Kwaidan', 'year': '1964',
        'director': '小林正树 (Masaki Kobayashi)', 'country': '日本',
        'genre': '剧情 / 恐怖 / 奇幻', 'runtime': '183分钟', 'douban': '8.5', 'imdb': '7.9',
        'synopsis': '根据小泉八云的日本怪谈集改编的四个故事：《黑发》——抛弃妻子的武士被亡妻的头发缠住；《雪女》——樵夫被雪女救下却违背了誓言；《无耳芳一》——盲僧为鬼魂演奏琵琶；《茶碗中》——武士看到茶碗中的脸。',
        'theme_analysis': '小林正树用舞台化的布景和鲜艳的色彩，创造了一个超越现实的怪谈世界。影片时长三小时，但每一个画面都像是一幅浮世绘。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意美术设计——所有的场景都是在摄影棚中搭建的，天空也是人工绘制的。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['雨月物语', '怪谈新耳袋'],
        'sources': [],
    },
    'art-of-the-devil': {
        'cn': '恶魔的艺术', 'en': 'Art of the Devil', 'year': '2004',
        'director': 'Tanit Jitnukul', 'country': '泰国',
        'genre': '恐怖 / 惊悚', 'runtime': '96分钟', 'douban': '6.4', 'imdb': '5.2',
        'synopsis': '富有的男性被他的情妇们联合起来用降头术报复。但降头术的反噬让所有人都陷入了恐怖的诅咒之中。',
        'theme_analysis': '泰国降头恐怖片的代表作。影片展示了泰国民间信仰中关于降头术的种种恐怖仪式，是东南亚恐怖类型的重要作品。',
        'viewing_guide': '### 最佳环境\n注意影片中的降头仪式场景——虽然有些特效简陋，但氛围营造相当成功。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['恶魔的艺术2', '厉鬼将映'],
        'sources': [],
    },
    'prometheus': {
        'cn': '普罗米修斯', 'en': 'Prometheus', 'year': '2012',
        'director': '雷德利·斯科特 (Ridley Scott)', 'country': '美国/英国',
        'genre': '科幻 / 惊悚 / 冒险', 'runtime': '124分钟', 'douban': '7.4', 'imdb': '7.0',
        'synopsis': '2093年，"普罗米修斯号"飞船前往遥远的星球，寻找人类起源的答案。考古学家伊丽莎白·肖和查理·霍洛威发现了一种被称为"工程师"的外星种族，但等待他们的不是答案，而是死亡。',
        'theme_analysis': '《异形》前传。斯科特用宏大的视觉效果和哲学问题——"我们从哪里来？"——重新定义了科幻恐怖类型。影片虽然受到争议，但其视觉设计和主题深度不容忽视。',
        'viewing_guide': '### 最佳环境\n大屏幕观看。注意影片开场——工程师在瀑布边喝下黑色液体，这是人类起源的暗示。\n\n### 注意细节\n注意"自动手术舱"场景——这是影史最恐怖的科幻场景之一。',
        'platforms': [
            {'name': 'Disney+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['异形', '深空失忆'],
        'sources': [],
    },
    'twilight': {
        'cn': '暮光之城', 'en': 'Twilight', 'year': '2008',
        'director': '凯瑟琳·哈德威克 (Catherine Hardwicke)', 'country': '美国',
        'genre': '剧情 / 爱情 / 惊悚', 'runtime': '122分钟', 'douban': '7.6', 'imdb': '5.3',
        'synopsis': '17岁的贝拉从凤凰城搬到华盛顿州的小镇福克斯，爱上了神秘的同学爱德华·卡伦。她发现爱德华是一个活了上百年的吸血鬼，而他们的爱情面临着来自吸血鬼家族和狼人族群的威胁。',
        'theme_analysis': '尽管受到评论界的批评，《暮光之城》系列成为了21世纪最具影响力的流行文化现象之一。它重新定义了青少年浪漫叙事，并引发了吸血鬼类型的复兴。',
        'viewing_guide': '### 最佳环境\n适合青少年观众。注意影片中蓝色的滤镜——这是影片视觉风格的标志。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['吸血鬼日记', '真爱如血'],
        'sources': [],
    },
    'the-mummy': {
        'cn': '木乃伊', 'en': 'The Mummy', 'year': '1999',
        'director': '斯蒂芬·索莫斯 (Stephen Sommers)', 'country': '美国',
        'genre': '剧情 / 动作 / 奇幻 / 冒险', 'runtime': '124分钟', 'douban': '7.9', 'imdb': '7.1',
        'synopsis': '1926年，图书管理员伊芙琳和她的兄弟乔纳森、前军人奥康纳来到哈姆纳塔，无意中唤醒了被诅咒3000年的大祭司伊莫顿。伊莫顿想要复活他的情人安克苏娜姆，并统治世界。',
        'theme_analysis': '1990年代冒险片的巅峰之作。布兰登·弗雷泽和蕾切尔·薇兹的化学反应，加上令人惊叹的特效，创造了一部完美的娱乐电影。',
        'viewing_guide': '### 最佳环境\n轻松娱乐观看。注意开场——古埃及的背叛和诅咒场景设定了一切。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['木乃伊归来', '夺宝奇兵'],
        'sources': [],
    },
    'ichi-the-killer': {
        'cn': '杀手阿一', 'en': 'Ichi the Killer', 'year': '2001',
        'director': '三池崇史 (Takashi Miike)', 'country': '日本',
        'genre': '剧情 / 喜剧 / 动作 / 惊悚 / 恐怖 / 犯罪', 'runtime': '129分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '黑帮组长安藤被谋杀，他的虐待狂手下垣原开始疯狂寻找凶手。与此同时，一个名叫阿一的神秘杀手在新宿街头屠杀黑帮成员。两人的对决即将展开。',
        'theme_analysis': '三池崇史最极端的作品之一。影片包含了大量的暴力和性虐待场面，但其核心是一个关于童年创伤和身份认同的悲剧故事。',
        'viewing_guide': '### 最佳环境\n绝对不要在饭后观看。影片包含极端暴力场面，在某些国家被禁。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['切肤之爱', '拜访者Q'],
        'sources': [],
    },
    'eraserhead': {
        'cn': '橡皮头', 'en': 'Eraserhead', 'year': '1977',
        'director': '大卫·林奇 (David Lynch)', 'country': '美国',
        'genre': '恐怖 / 奇幻', 'runtime': '89分钟', 'douban': '7.8', 'imdb': '7.3',
        'synopsis': '亨利·斯宾塞生活在一个工业废墟般的世界中。他的女友玛丽生下了一个畸形的"婴儿"，然后离开了他。亨利独自照顾这个怪物，在孤独和恐惧中逐渐崩溃。',
        'theme_analysis': '大卫·林奇的第一部长片，也是他最个人化的作品。影片的黑白影像和工业噪音创造了一种无法描述的焦虑感——这是对做父亲恐惧的最极端表达。',
        'viewing_guide': '### 最佳环境\n深夜独自观看。注意影片的声音设计——工业噪音和低沉的嗡嗡声是恐惧的主要来源。\n\n### 心理准备\n这是影史最"怪异"的电影之一。不要试图"理解"它——感受它。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['蓝丝绒', '穆赫兰道'],
        'sources': [],
    },
    'martyrs': {
        'cn': '殉道者', 'en': 'Martyrs', 'year': '2008',
        'director': '巴斯卡·劳吉哈 (Pascal Laugier)', 'country': '法国/加拿大',
        'genre': '剧情 / 惊悚 / 恐怖', 'runtime': '99分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '露西在童年时被绑架并遭受酷刑，长大后她找到了当年的施虐者一家并残忍地杀害了他们。但她的朋友安娜发现，这一切背后隐藏着一个关于"殉道者"的邪教组织——他们相信通过极端的痛苦可以窥见死后的世界。',
        'theme_analysis': '法国极端电影（New French Extremity）的代表作。《殉道者》将恐怖片推向了哲学的高度——它质问观众：为了知道死后的世界，你愿意承受多大的痛苦？',
        'viewing_guide': '### 最佳环境\n绝对不要在饭后观看。影片包含极端的暴力和心理折磨场面，是影史最令人不安的电影之一。\n\n### 心理准备\n这不是娱乐电影。它是一个关于痛苦、信仰和人类极限的残酷寓言。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['身在其中', '高压电'],
        'sources': [],
    },
    'the-shape-of-water': {
        'cn': '水形物语', 'en': 'The Shape of Water', 'year': '2017',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '美国',
        'genre': '剧情 / 爱情 / 奇幻', 'runtime': '123分钟', 'douban': '7.2', 'imdb': '7.3',
        'synopsis': '1962年的巴尔的摩，哑女艾莉莎在政府实验室做清洁工。她发现了一个被囚禁的两栖人形生物，两人之间产生了深厚的感情。当实验室决定解剖这个生物时，艾莉莎决定帮助它逃脱。',
        'theme_analysis': '德尔·托罗的"成人童话"，赢得了奥斯卡最佳影片。影片探讨了边缘人群的团结——哑女、同性恋邻居、黑人同事和被压迫的生物——对抗冷酷的权力结构。',
        'viewing_guide': '### 最佳环境\n注意影片的色彩——绿色和水蓝色主导了一切，创造了一个梦幻般的1950年代世界。\n\n### 注意细节\n注意影片中的音乐——艾莉莎无法说话，但音乐和舞蹈成为了她的表达方式。',
        'platforms': [
            {'name': 'Disney+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['潘神的迷宫', '地狱男爵'],
        'sources': [],
    },
    'shoah': {
        'cn': '浩劫', 'en': 'Shoah', 'year': '1985',
        'director': '克洛德·朗兹曼 (Claude Lanzmann)', 'country': '法国',
        'genre': '纪录片 / 历史 / 战争', 'runtime': '566分钟（9小时26分钟）', 'douban': '9.4', 'imdb': '8.7',
        'synopsis': '朗兹曼花了11年时间采访了纳粹大屠杀的幸存者、目击者和施害者。影片没有使用任何历史档案 footage，只有当下的访谈和集中营遗址的画面。',
        'theme_analysis': '影史最伟大的纪录片。朗兹曼坚持不用档案 footage，因为他认为那些影像已经被纳粹的视角污染了。影片的长度——九个半小时——本身就是一种道德立场：你必须花时间来面对这段历史。',
        'viewing_guide': '### 最佳环境\n分多天观看。注意朗兹曼的采访技巧——他让幸存者用自己的话讲述，从不打断。\n\n### 心理准备\n这是影史最沉重的电影之一。做好情感上的准备。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['夜与雾', '辛德勒的名单'],
        'sources': [],
    },
    'the-abyss': {
        'cn': '深渊', 'en': 'The Abyss', 'year': '1989',
        'director': '詹姆斯·卡梅隆 (James Cameron)', 'country': '美国',
        'genre': '剧情 / 科幻 / 冒险 / 惊悚', 'runtime': '140分钟', 'douban': '8.0', 'imdb': '7.5',
        'synopsis': '美国核潜艇在加勒比海沉没，一支由石油工人组成的救援队被派往深海打捞。在接近深渊的过程中，他们发现了神秘的外星生物，而美苏之间的紧张关系 threatens 整个任务。',
        'theme_analysis': '卡梅隆用革命性的水下摄影和CGI技术（"伪水蛇"是影史第一个CGI角色），创造了一部关于和平与理解的科幻杰作。影片的拍摄条件极其艰苦——演员在水下拍摄了数周。',
        'viewing_guide': '### 最佳环境\n大屏幕观看。注意水下场景——卡梅隆真的在水下拍摄了大部分镜头。\n\n### 注意细节\n注意"伪水蛇"场景——这是影史第一个完全由电脑生成的角色。',
        'platforms': [
            {'name': 'Disney+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['异形', '终结者'],
        'sources': [],
    },
    'train-to-busan': {
        'cn': '釜山行', 'en': 'Train to Busan', 'year': '2016',
        'director': '延相昊 (Yeon Sang-ho)', 'country': '韩国',
        'genre': '动作 / 惊悚 / 灾难', 'runtime': '118分钟', 'douban': '8.6', 'imdb': '7.6',
        'synopsis': '基金经理石宇带着女儿秀安乘坐高铁去釜山看望前妻。列车启动后，一名感染丧尸病毒的女子登上了列车，病毒迅速蔓延。石宇和乘客们必须在到达釜山之前 survive。',
        'theme_analysis': '韩国丧尸片的巅峰之作。延相昊用密闭的列车空间创造了极致的紧张感，同时通过不同角色的选择探讨了人性——自私与牺牲、恐惧与勇气。',
        'viewing_guide': '### 最佳环境\n大屏幕观看。注意马东锡饰演的摔跤手——他是影史最迷人的"硬汉"角色之一。\n\n### 注意细节\n注意列车的空间设计——每一节车厢都是一个独立的世界。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['僵尸世界大战', '王国'],
        'sources': [],
    },
    'king-kong': {
        'cn': '金刚', 'en': 'King Kong', 'year': '1933',
        'director': '梅里安·C·库珀 / 欧内斯特·B·舍德萨克', 'country': '美国',
        'genre': '动作 / 奇幻 / 冒险', 'runtime': '100分钟', 'douban': '7.9', 'imdb': '7.9',
        'synopsis': '电影制片人卡尔·德纳姆带领探险队前往神秘的骷髅岛，发现了巨大的猩猩金刚。金刚被带回纽约展览，却在帝国大厦顶端与飞机展开了一场史诗般的对决。',
        'theme_analysis': '影史最伟大的怪兽电影。金刚——"它是 beauty 杀死了 beast"——是电影史上最令人同情的怪物。威利斯·奥布莱恩的定格动画是特效史上的里程碑。',
        'viewing_guide': '### 最佳环境\n注意1933年的定格动画——虽然用今天的标准来看很原始，但在当时创造了奇迹。\n\n### 注意细节\n注意金刚与安的互动——通过定格动画传达情感，这是奥布莱恩最伟大的成就。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['哥斯拉', '金刚大战哥斯拉'],
        'sources': [],
    },
    'the-devils-backbone': {
        'cn': '鬼童院', 'en': "The Devil's Backbone", 'year': '2001',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '西班牙/墨西哥',
        'genre': '剧情 / 悬疑 / 恐怖 / 奇幻', 'runtime': '106分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '1939年，西班牙内战末期，孤儿卡洛斯被送到一个偏远的孤儿院。那里有一个关于失踪男孩和隐藏金条的传说。卡洛斯逐渐发现，孤儿院里真的有幽灵存在。',
        'theme_analysis': '德尔·托罗最被低估的作品之一。影片用恐怖类型探讨了战争对儿童的影响——"什么是一个在战争中死去的幽灵？"这是一个炸弹，还是一个孩子？',
        'viewing_guide': '### 最佳环境\n注意德尔·托罗对西班牙内战背景的描绘——孤儿院是西班牙社会的一个缩影。\n\n### 注意细节\n注意"defused bomb"——它矗立在孤儿院的庭院中，象征着未爆发的暴力。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['潘神的迷宫', '水形物语'],
        'sources': [],
    },
    'coraline': {
        'cn': '鬼妈妈', 'en': 'Coraline', 'year': '2009',
        'director': '亨利·塞利克 (Henry Selick)', 'country': '美国',
        'genre': '动画 / 奇幻 / 冒险', 'runtime': '100分钟', 'douban': '8.3', 'imdb': '7.7',
        'synopsis': '小女孩卡洛琳搬进新家后，发现了一扇通往平行世界的小门。那里的"另一个妈妈"和"另一个爸爸"对她百依百顺，但所有人都长着纽扣眼睛。当"另一个妈妈"想把卡洛琳永远留下时，她必须拯救自己和她的父母。',
        'theme_analysis': '尼尔·盖曼的故事通过定格动画被完美地呈现出来。影片探讨了"完美父母"的幻想和真正的爱的区别——"另一个妈妈"提供了一切，除了自由。',
        'viewing_guide': '### 最佳环境\n适合全家观看（但较小的孩子可能会害怕）。注意影片的定格动画——每一个场景都是手工制作的。\n\n### 注意细节\n注意"另一个世界"的色彩——它比现实世界更加鲜艳，但也更加虚假。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['圣诞夜惊魂', '僵尸新娘'],
        'sources': [],
    },
    'shutter': {
        'cn': '鬼影', 'en': 'Shutter', 'year': '2004',
        'director': '班庄·比辛达拿刚 / 柏德潘·王般', 'country': '泰国',
        'genre': '悬疑 / 惊悚 / 恐怖', 'runtime': '97分钟', 'douban': '7.6', 'imdb': '7.0',
        'synopsis': '摄影师图恩和女友珍在一场车祸后，发现他们的照片中总是出现神秘的白色影子。图恩逐渐意识到，这个幽灵与他过去的一个可怕秘密有关。',
        'theme_analysis': '泰国恐怖片的巅峰之作。影片的 twist ending ——图恩背上的幽灵——是亚洲恐怖片最令人震惊的结局之一。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片中的照片——每一张都隐藏着线索。\n\n### 注意细节\n注意结尾——图恩在镜子中看到背上的幽灵。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['鬼来电', '厉鬼将映'],
        'sources': [],
    },
    'poltergeist': {
        'cn': '鬼驱人', 'en': 'Poltergeist', 'year': '1982',
        'director': '托比·霍珀 (Tobe Hooper)', 'country': '美国',
        'genre': '恐怖 / 奇幻', 'runtime': '114分钟', 'douban': '7.2', 'imdb': '7.3',
        'synopsis': '弗雷林一家搬进了新房子，但小女儿卡罗尔·安开始与电视中的"声音"对话。很快，家中的家具开始移动，幽灵绑架了卡罗尔·安，将她拉入了另一个维度。',
        'theme_analysis': '1980年代恐怖片的经典之作。影片将郊区家庭的日常生活与超自然恐怖结合，"它们来了"成为了流行文化的标志性台词。影片的诅咒传说——多名演员在拍摄后不幸去世——也为它增添了神秘色彩。',
        'viewing_guide': '### 最佳环境\n注意影片中的特效——尤其是"树吃男孩"和"厨房里的椅子堆叠"场景——在当时是革命性的。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼入侵', '鬼庄园'],
        'sources': [],
    },
    'underworld': {
        'cn': '黑夜传说', 'en': 'Underworld', 'year': '2003',
        'director': '伦·怀斯曼 (Len Wiseman)', 'country': '美国/英国/德国/匈牙利',
        'genre': '动作 / 惊悚 / 奇幻', 'runtime': '121分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '吸血鬼战士塞莱娜发现了狼人计划绑架人类医生迈克尔·科文的阴谋。迈克尔是亚历山大·科维努斯的直系后代，他的血液可能终结吸血鬼和狼人之间的千年战争。',
        'theme_analysis': '凯特·贝金赛尔饰演的塞莱娜成为了21世纪最标志性的动作女英雄之一。影片将黑色皮革美学、哥特氛围和动作场面完美融合，开创了"吸血鬼动作片"的子类型。',
        'viewing_guide': '### 最佳环境\n注意影片的蓝色滤镜和黑色皮革服装——这是影片视觉风格的标志。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['刀锋战士', '吸血鬼猎人巴菲'],
        'sources': [],
    },
    'dancer-in-the-dark': {
        'cn': '黑暗中的舞者', 'en': 'Dancer in the Dark', 'year': '2000',
        'director': '拉斯·冯·提尔 (Lars von Trier)', 'country': '丹麦/德国/荷兰/意大利/美国/英国/法国/瑞典/芬兰/冰岛/阿根廷/挪威/台湾/比利时',
        'genre': '剧情 / 歌舞', 'runtime': '140分钟', 'douban': '8.2', 'imdb': '8.0',
        'synopsis': '捷克移民塞尔玛在美国的一家工厂工作，她患有遗传性眼病，即将失明。她为儿子积攒手术费用，却被警察比尔偷走了钱。在绝望中，塞尔玛杀死了比尔，并被判处死刑。',
        'theme_analysis': '拉斯·冯·提尔用最残酷的剧情和最美丽的歌舞场面，创造了一个关于牺牲和母爱的悲剧。比约克的表演——以及她创作的音乐——让这部影片成为了无法复制的独特体验。',
        'viewing_guide': '### 最佳环境\n做好哭泣的准备。注意影片中的歌舞场景——它们只发生在塞尔玛的想象中，是她逃避残酷现实的方式。\n\n### 心理准备\n这是影史最令人心碎的结局之一。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['破浪', '狗镇'],
        'sources': [],
    },
    'the-thin-blue-line': {
        'cn': '细细的蓝线', 'en': 'The Thin Blue Line', 'year': '1988',
        'director': '埃罗尔·莫里斯 (Errol Morris)', 'country': '美国',
        'genre': '纪录片 / 犯罪', 'runtime': '101分钟', 'douban': '8.8', 'imdb': '8.0',
        'synopsis': '1976年，达拉斯警官罗伯特·伍德在一次交通检查中被枪杀。兰道夫·亚当斯被错误地定罪并判处死刑。莫里斯通过重新调查，发现了检察官和关键证人的谎言，最终帮助亚当斯获得了释放。',
        'theme_analysis': '莫里斯用"真实电影"的风格——重演场景、直接访谈和菲利普·格拉斯的配乐——彻底改变了纪录片的形式。这部影片不仅解救了一个无辜的人，也重新定义了纪录片的力量。',
        'viewing_guide': '### 最佳环境\n注意莫里斯的访谈风格——他用一种叫做"Interrotron"的设备让受访者直视镜头，创造了前所未有的亲密感。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['福斯特对话尼克松', '战争迷雾'],
        'sources': [],
    },
    'the-vampire-diaries': {
        'cn': '吸血鬼日记', 'en': 'The Vampire Diaries', 'year': '2009-2017',
        'director': '马科斯·西恩加等', 'country': '美国',
        'genre': '剧情 / 爱情 / 恐怖 / 奇幻', 'runtime': '每集41-45分钟，共8季171集', 'douban': '8.4', 'imdb': '7.7',
        'synopsis': '弗吉尼亚州神秘瀑布镇，高中生埃琳娜·吉尔伯特在两个吸血鬼兄弟——善良 Stefan 和邪恶 Damon 之间摇摆。随着剧情发展，越来越多的超自然生物出现在这个小镇上。',
        'theme_analysis': 'CW电视台最成功的剧集之一。它将青少年浪漫叙事与超自然元素完美融合，伊恩·萨默海尔德饰演的Damon Salvatore成为了电视史上最迷人的反派之一。',
        'viewing_guide': '### 最佳环境\n binge-watch 首选。注意Damon的讽刺台词——他是剧集最大的吸引力。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['暮光之城', '真爱如血'],
        'sources': [],
    },
    'dracula': {
        'cn': '德古拉', 'en': 'Dracula', 'year': '1931',
        'director': '托德·布朗宁 (Tod Browning)', 'country': '美国',
        'genre': '恐怖 / 奇幻', 'runtime': '75分钟', 'douban': '7.7', 'imdb': '7.4',
        'synopsis': '房产经纪人伦菲尔德前往特兰西瓦尼亚为德古拉伯爵在伦敦购买房产。他不知道德古拉是一个吸血鬼。德古拉来到伦敦后，开始恐吓居民，直到范海辛教授揭露了他的真面目。',
        'theme_analysis': '贝拉·卢戈西饰演的德古拉——"我从来不喝……酒"——是影史最经典的吸血鬼形象。卢戈西的发音和姿态定义了后世所有吸血鬼的表演方式。',
        'viewing_guide': '### 最佳环境\n注意卢戈西的表演——他夸张但迷人的表演风格是1930年代恐怖片的标志。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['诺斯费拉图', '科学怪人'],
        'sources': [],
    },
    'i-saw-the-devil': {
        'cn': '看见恶魔', 'en': 'I Saw the Devil', 'year': '2010',
        'director': '金知云 (Kim Jee-woon)', 'country': '韩国',
        'genre': '剧情 / 惊悚 / 犯罪', 'runtime': '141分钟', 'douban': '7.9', 'imdb': '7.8',
        'synopsis': '国情院特工秀贤的未婚妻被连环杀手张京哲残忍杀害。秀贤发誓复仇，但他没有杀死张京哲，而是反复追捕和释放他，让他经历恐惧。但秀贤逐渐发现，复仇正在将他变成另一个怪物。',
        'theme_analysis': '韩国复仇电影的巅峰之作。李秉宪和崔岷植的表演令人窒息，影片探讨了复仇的循环——当你凝视深渊时，深渊也在凝视你。',
        'viewing_guide': '### 最佳环境\n不要在饭后观看。影片包含极端暴力场面。\n\n### 心理准备\n这是影史最残酷的复仇电影之一。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['老男孩', '追击者'],
        'sources': [],
    },
    'funny-games': {
        'cn': '趣味游戏', 'en': 'Funny Games', 'year': '1997',
        'director': '迈克尔·哈内克 (Michael Haneke)', 'country': '奥地利',
        'genre': '剧情 / 惊悚 / 恐怖', 'runtime': '108分钟', 'douban': '7.4', 'imdb': '7.5',
        'synopsis': '一家人在湖边别墅度假时，被两个年轻人皮特和保罗绑架和折磨。施虐者打破第四面墙与观众对话，质问观众为什么喜欢看暴力电影。',
        'theme_analysis': '哈内克最残酷的作品。影片不是关于暴力本身，而是关于观众对暴力的消费——当保罗用遥控器"倒带"让受害者复活时，哈内克直接质问了我们作为观众的共谋关系。',
        'viewing_guide': '### 最佳环境\n哈内克在2007年拍摄了美版翻拍，内容几乎完全相同。注意影片中几乎没有直接的暴力画面——恐怖来自对暴力的期待，而不是暴力本身。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['隐藏摄像机', '白丝带'],
        'sources': [],
    },
    'let-the-right-one-in': {
        'cn': '生人勿进', 'en': 'Let the Right One In', 'year': '2008',
        'director': '托马斯·阿尔弗雷德森 (Tomas Alfredson)', 'country': '瑞典',
        'genre': '剧情 / 爱情 / 恐怖', 'runtime': '114分钟', 'douban': '7.6', 'imdb': '7.9',
        'synopsis': '1980年代的斯德哥尔摩郊区，孤独的男孩奥斯卡被同学欺凌。他结识了隔壁新搬来的女孩艾莉，发现她是一个吸血鬼。两人之间产生了深厚的情感，但艾莉的存在带来了一连串的死亡。',
        'theme_analysis': '当代最好的吸血鬼电影之一。阿尔弗雷德森用冷色调和缓慢的节奏，讲述了一个关于孤独和友谊的故事——"生人勿进"既是吸血鬼的法则，也是青春期孤独的隐喻。',
        'viewing_guide': '### 最佳环境\n注意影片中的雪景——白色的雪与红色的血形成了强烈的对比。\n\n### 注意细节\n注意泳池场景——奥斯卡在水下，艾莉在池边为他复仇。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['唯爱永生', '夜访吸血鬼'],
        'sources': [],
    },
    'pearl': {
        'cn': '珀尔', 'en': 'Pearl', 'year': '2022',
        'director': '缇·威斯特 (Ti West)', 'country': '美国/加拿大',
        'genre': '剧情 / 恐怖', 'runtime': '102分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '1918年，德克萨斯州的年轻女子珀尔被困在农场上，照顾瘫痪的父亲和压抑的母亲。她渴望成为明星，逃离农场的生活。当机会来临时，她的欲望和压抑最终爆发为暴力。',
        'theme_analysis': '《X》的前传，米娅·高斯用惊人的表演塑造了一个令人同情又令人恐惧的角色。影片用1950年代音乐剧的视觉风格讲述了一个精神崩溃的故事，创造了独特的反差。',
        'viewing_guide': '### 最佳环境\n建议先看《珀尔》再看《X》，最后看《玛克辛》(2024)。这是一个完整的三部曲。\n\n### 注意细节\n注意米娅·高斯的独白——结尾她对着镜头微笑长达两分钟，这是影史最令人不安的表演之一。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
            {'name': 'Apple TV+', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['X', '玛克辛'],
        'sources': [],
    },
    'creepshow': {
        'cn': '鬼作秀', 'en': 'Creepshow', 'year': '1982',
        'director': '乔治·A·罗梅罗 (George A. Romero)', 'country': '美国',
        'genre': '喜剧 / 恐怖 / 奇幻', 'runtime': '120分钟', 'douban': '7.1', 'imdb': '6.6',
        'synopsis': '根据斯蒂芬·金的漫画风格改编的五个恐怖故事：《父亲节》——被谋杀的富豪父亲从坟墓中归来；《异形杂草》——陨石带来的植物入侵；《箱子》——一个古老箱子里的怪物；《被溺死的恶魔》——被谋杀的商人归来复仇；《它们爬到你身上》——蟑螂占领了亿万富翁的公寓。',
        'theme_analysis': '罗梅罗和斯蒂芬·金的合作，是对1950年代EC恐怖漫画的致敬。影片用鲜艳的色彩和卡通化的风格，创造了一部充满恶趣味的恐怖经典。',
        'viewing_guide': '### 最佳环境\n轻松娱乐观看。注意影片的漫画风格——场景之间的过渡使用了漫画画格。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼作秀2', '鬼作秀3'],
        'sources': [],
    },
    'the-amityville-horror': {
        'cn': '鬼哭神嚎', 'en': 'The Amityville Horror', 'year': '1979',
        'director': '斯图尔特·罗森博格 (Stuart Rosenberg)', 'country': '美国',
        'genre': '恐怖 / 惊悚', 'runtime': '117分钟', 'douban': '6.7', 'imdb': '6.2',
        'synopsis': '卢茨一家搬进了纽约长岛的一栋房子，却不知道这里曾发生过灭门惨案。很快，房子中的超自然现象开始影响家人——苍蝇聚集、墙壁流血、父亲乔治逐渐变得暴躁和危险。',
        'theme_analysis': '根据真实事件改编的经典鬼屋电影。"阿米蒂维尔鬼屋"成为了美国最著名的鬼屋之一，这部影片开创了"凶宅"恐怖类型的许多套路。',
        'viewing_guide': '### 最佳环境\n注意影片中的著名场景——眼睛像窗户的房子（虽然这个设计是在续集中才完全确立的）。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['驱魔人', '鬼入侵'],
        'sources': [],
    },
    'dark-water': {
        'cn': '鬼水怪谈', 'en': 'Dark Water', 'year': '2002',
        'director': '中田秀夫 (Hideo Nakata)', 'country': '日本',
        'genre': '剧情 / 恐怖 / 惊悚', 'runtime': '101分钟', 'douban': '7.0', 'imdb': '6.6',
        'synopsis': '离婚后的母亲松原淑美带着女儿搬进了一栋便宜的公寓。天花板不断渗水，楼上却无人居住。淑美逐渐发现，这栋公寓中有一个被遗忘的幽灵——一个被母亲遗弃的小女孩。',
        'theme_analysis': '中田秀夫继《午夜凶铃》后的又一部杰作。影片将鬼屋恐怖与母女情感结合，探讨了遗弃和母爱。结局——淑美选择与幽灵女儿永远在一起——是日式恐怖最令人心碎的结局之一。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片中的水——它既是恐怖的载体，也是母爱的象征。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['午夜凶铃', '回路'],
        'sources': [],
    },
    'cronos': {
        'cn': '魔鬼银爪', 'en': 'Cronos', 'year': '1993',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '墨西哥',
        'genre': '剧情 / 恐怖', 'runtime': '92分钟', 'douban': '7.0', 'imdb': '6.6',
        'synopsis': '古董商耶稣·格里斯发现了一件16世纪的炼金术装置"克洛诺斯"，它能给予使用者永生，但需要吸食人血。一个生病的富商派遣他的侄子追踪这个装置，格里斯的家庭因此被卷入了一场噩梦。',
        'theme_analysis': '德尔·托罗的长片处女作。影片用独特的视觉风格和黑色幽默，重新诠释了吸血鬼神话。"克洛诺斯"装置——一个机械昆虫——是德尔·托罗标志性的生物设计。',
        'viewing_guide': '### 最佳环境\n注意德尔·托罗对墨西哥天主教文化的描绘——十字架和吸血鬼意象的融合。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼童院', '潘神的迷宫'],
        'sources': [],
    },
    'life': {
        'cn': '异星觉醒', 'en': 'Life', 'year': '2017',
        'director': '丹尼尔·伊斯皮诺萨 (Daniel Espinosa)', 'country': '美国',
        'genre': '科幻 / 惊悚 / 恐怖', 'runtime': '104分钟', 'douban': '7.0', 'imdb': '6.6',
        'synopsis': '国际空间站上的宇航员发现了一颗来自火星的生命样本，他们将其命名为"卡尔文"。但当卡尔文开始快速生长并攻击船员时，他们意识到这个生物远比他们想象的更聪明和危险。',
        'theme_analysis': '《异形》的现代致敬。虽然剧本受到批评，但影片的视觉效果和紧张氛围令人印象深刻。结尾的 twist 是影史最令人震惊的之一。',
        'viewing_guide': '### 最佳环境\n大屏幕观看。注意零重力场景——影片用精心设计的摄影和特效呈现了太空中的失重状态。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['异形', '普罗米修斯'],
        'sources': [],
    },
    'pandorum': {
        'cn': '深空失忆', 'en': 'Pandorum', 'year': '2009',
        'director': '克里斯蒂安·阿瓦特 (Christian Alvart)', 'country': '德国/英国',
        'genre': '动作 / 科幻 / 惊悚 / 恐怖', 'runtime': '108分钟', 'douban': '7.2', 'imdb': '6.7',
        'synopsis': '宇航员鲍尔从深眠中醒来，发现飞船"极乐空间号"上已经充满了变异的怪物。他必须在失忆和幻觉中 survival，同时揭开飞船任务的真相。',
        'theme_analysis': '被低估的科幻恐怖片。影片将《异形》式的密闭空间恐怖与心理惊悚结合，"深空失忆症"——长期太空旅行导致的精神崩溃——是影片的核心概念。',
        'viewing_guide': '### 最佳环境\n注意影片中的灯光设计——黑暗的走廊和闪烁的灯光创造了极致的紧张感。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['异形', '深空失忆'],
        'sources': [],
    },
    'true-blood': {
        'cn': '真爱如血', 'en': 'True Blood', 'year': '2008-2014',
        'director': '艾伦·鲍尔等', 'country': '美国',
        'genre': '剧情 / 奇幻', 'runtime': '每集50-60分钟，共7季80集', 'douban': '7.7', 'imdb': '7.9',
        'synopsis': 'Louisiana 小镇邦唐普，吸血鬼已经"出柜"并寻求与人类共存。女服务员苏琪·斯塔克豪斯拥有读心术，她爱上了吸血鬼比尔·康普顿。但随着更多的超自然生物出现，小镇陷入了混乱。',
        'theme_analysis': 'HBO用吸血鬼类型探讨了美国的种族、性和宗教问题。影片的南方哥特氛围和黑色幽默让它区别于其他吸血鬼剧集。',
        'viewing_guide': '### 最佳环境\n binge-watch 首选。注意片头的沼泽风景和"Bad Things"主题曲。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['吸血鬼日记', '暮光之城'],
        'sources': [],
    },
    'frankenstein-1931': {
        'cn': '科学怪人', 'en': 'Frankenstein', 'year': '1931',
        'director': '詹姆斯·惠尔 (James Whale)', 'country': '美国',
        'genre': '科幻 / 恐怖', 'runtime': '70分钟', 'douban': '7.9', 'imdb': '7.8',
        'synopsis': '科学家亨利·弗兰肯斯坦用尸体拼凑创造生命，但他的造物——一个被误解的怪物——成为了社会的弃儿。当怪物杀死了一个孩子后，村民们的愤怒达到了顶点。',
        'theme_analysis': '环球怪物电影的巅峰。波利斯·卡洛夫饰演的怪物不需要台词就能让观众流泪——他是影史最可怜的"怪物"。',
        'viewing_guide': '### 最佳环境\n建议观看修复版。注意卡洛夫的表演——他用眼神和身体语言传达了无尽的悲伤。',
        'platforms': [
            {'name': 'YouTube', 'status': '🌐', 'note': '用户上传'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['德古拉', '木乃伊'],
        'sources': [],
    },
    'eden-lake': {
        'cn': '伊甸湖', 'en': 'Eden Lake', 'year': '2008',
        'director': '詹姆斯·瓦特金斯 (James Watkins)', 'country': '英国',
        'genre': '惊悚 / 恐怖', 'runtime': '91分钟', 'douban': '7.2', 'imdb': '6.7',
        'synopsis': '幼儿园老师珍妮和男友史蒂夫去伊甸湖度假，却遭遇了一群青少年流氓的骚扰。冲突逐渐升级，史蒂夫被杀害，珍妮在森林中逃亡，最终发现暴力循环无法打破。',
        'theme_analysis': '英国"hoodie horror"的代表作。影片将阶级恐惧和青少年暴力结合，创造了一个令人窒息的恐怖体验。结局——没有救赎，只有绝望——是影史最令人心碎的之一。',
        'viewing_guide': '### 最佳环境\n不要在心情好的时候观看。影片的结局极其残酷。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['狼溪', '陌生人'],
        'sources': [],
    },
    'wolf-creek': {
        'cn': '狼溪', 'en': 'Wolf Creek', 'year': '2005',
        'director': '克瑞格·麦克林恩 (Greg McLean)', 'country': '澳大利亚',
        'genre': '恐怖 / 惊悚', 'runtime': '99分钟', 'douban': '6.6', 'imdb': '6.2',
        'synopsis': '三个背包客在澳大利亚内陆的狼溪陨石坑露营，车辆无法启动后被当地人米克·泰勒"帮助"。但这个看似友好的猎人是澳洲最臭名昭著的连环杀手之一。',
        'theme_analysis': '根据真实事件改编的澳大利亚恐怖片。米克·泰勒——"那不是刀，这才是刀"——是影史最恐怖的杀手之一，他的存在主义虚无主义让影片超越了普通的砍杀片。',
        'viewing_guide': '### 最佳环境\n不要在计划去澳大利亚旅行前观看。影片中的内陆风景极其美丽但同样致命。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['伊甸湖', '德州电锯杀人狂'],
        'sources': [],
    },
    'crimson-peak': {
        'cn': '猩红山峰', 'en': 'Crimson Peak', 'year': '2015',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '美国/加拿大',
        'genre': '剧情 / 悬疑 / 惊悚 / 恐怖', 'runtime': '119分钟', 'douban': '6.5', 'imdb': '6.5',
        'synopsis': '美国作家伊迪丝·库欣嫁给了英国男爵托马斯·夏普，搬到了他的家族庄园"猩红山峰"。她发现庄园中充满了秘密——托马斯和他的姐姐露西尔隐藏着一个可怕的真相，而庄园中的幽灵试图警告她。',
        'theme_analysis': '德尔·托罗对哥特小说的致敬。影片用华丽的布景和服装，创造了一个关于背叛和谋杀的黑暗童话。虽然被宣传为恐怖片，但它实际上是一部哥特爱情片。',
        'viewing_guide': '### 最佳环境\n注意影片的美术设计——庄园本身就是一件艺术品，每一扇门和每一面墙都隐藏着秘密。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['潘神的迷宫', '鬼入侵'],
        'sources': [],
    },
    'doctor-sleep': {
        'cn': '睡梦医生', 'en': 'Doctor Sleep', 'year': '2019',
        'director': '迈克·弗拉纳根 (Mike Flanagan)', 'country': '美国',
        'genre': '剧情 / 惊悚 / 恐怖 / 奇幻', 'runtime': '152分钟', 'douban': '7.1', 'imdb': '7.3',
        'synopsis': '《闪灵》的续集。成年后的丹尼·托伦斯仍在与"闪灵"能力和酒精成瘾作斗争。他遇到了拥有强大"闪灵"能力的小女孩艾布拉，她正被一个名为"真结"的吸血鬼组织追杀。丹尼必须面对他过去的创伤，保护艾布拉。',
        'theme_analysis': '弗拉纳根成功地将斯蒂芬·金的小说和库布里克的《闪灵》结合在一起。影片不仅是恐怖片，更是一部关于成瘾、创伤和救赎的深刻作品。',
        'viewing_guide': '### 最佳环境\n建议先看《闪灵》再看本片。注意影片中对《闪灵》场景的还原——尤其是远望酒店的回归。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['闪灵', '鬼入侵'],
        'sources': [],
    },
    'turistas': {
        'cn': '游客止步', 'en': 'Turistas', 'year': '2006',
        'director': '约翰·斯托克韦尔 (John Stockwell)', 'country': '美国',
        'genre': '惊悚 / 恐怖', 'runtime': '93分钟', 'douban': '5.9', 'imdb': '5.4',
        'synopsis': '一群年轻游客在巴西旅行时遭遇车祸，被迫滞留在偏远的海滩上。他们被当地的器官贩卖组织盯上，成为了解剖台上的猎物。',
        'theme_analysis': '"torture porn"时代的代表作之一。影片将旅游恐怖和器官贩卖结合，虽然质量一般，但代表了2000年代中期恐怖片的某种趋势。',
        'viewing_guide': '### 最佳环境\n注意巴西海滩的风景——美丽的自然与人类的残忍形成了讽刺的对比。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['伊甸湖', '人皮客栈'],
        'sources': [],
    },
    'the-strangers': {
        'cn': '陌生人', 'en': 'The Strangers', 'year': '2008',
        'director': '布莱恩·伯蒂诺 (Bryan Bertino)', 'country': '美国',
        'genre': '惊悚 / 恐怖', 'runtime': '86分钟', 'douban': '6.5', 'imdb': '6.1',
        'synopsis': '克里斯汀和詹姆斯在郊区的度假屋中度过一个安静的夜晚。三个戴着面具的陌生人突然出现，没有动机，没有解释，只是想要折磨和杀死他们。',
        'theme_analysis': '"因为你们在家"——这是影史最恐怖的台词之一。影片拒绝提供任何动机或背景，创造了一种纯粹的、无意义的恐怖。',
        'viewing_guide': '### 最佳环境\n深夜独自观看。注意影片的节奏——缓慢的积累到最后15分钟的爆发。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['伊甸湖', '狼溪'],
        'sources': [],
    },
    'cold-fish': {
        'cn': '冰冷热带鱼', 'en': 'Cold Fish', 'year': '2010',
        'director': '园子温 (Sion Sono)', 'country': '日本',
        'genre': '剧情 / 惊悚 / 犯罪', 'runtime': '146分钟', 'douban': '7.5', 'imdb': '7.4',
        'synopsis': '热带鱼店老板社本信行被同行村田幸雄胁迫参与谋杀和碎尸。村田是一个魅力十足的疯子，他用洗脑和恐吓将社本逼入绝境。社本最终爆发了。',
        'theme_analysis': '园子温根据真实事件改编的作品。影片将黑色喜剧和极端暴力结合，探讨了压抑与爆发的主题。结尾的血腥场面是影史最令人震惊的之一。',
        'viewing_guide': '### 最佳环境\n不要在饭后观看。园子温的电影总是充满了不可预测的暴力。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['爱的曝光', '恋之罪'],
        'sources': [],
    },
    'the-medium': {
        'cn': '灵媒', 'en': 'The Medium', 'year': '2021',
        'director': '班庄·比辛达拿刚 (Banjong Pisanthanakun)', 'country': '泰国/韩国',
        'genre': '恐怖', 'runtime': '130分钟', 'douban': '6.5', 'imdb': '6.5',
        'synopsis': '泰国东北部的一个萨满家族，尼姆是巴扬神的灵媒。当她的侄女敏开始表现出异常行为时，尼姆发现敏被多个恶灵附身。影片以伪纪录片的形式记录了这场驱魔的恐怖过程。',
        'theme_analysis': '班庄（《鬼影》《鬼夫》导演）和韩国制作人罗泓轸（《哭声》导演）的合作。影片将泰国萨满教和伪纪录片形式结合，创造了前所未有的恐怖体验。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片的后半部分——节奏突然加快，恐怖场面密集爆发。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼影', '哭声'],
        'sources': [],
    },
    'love-exposure': {
        'cn': '爱的曝光', 'en': 'Love Exposure', 'year': '2008',
        'director': '园子温 (Sion Sono)', 'country': '日本',
        'genre': '剧情 / 喜剧 / 动作 / 爱情', 'runtime': '237分钟', 'douban': '8.3', 'imdb': '8.0',
        'synopsis': '高中生悠从小在虔诚的天主教家庭长大，渴望像父亲一样犯罪以获得忏悔的机会。他成为了一名偷拍狂，但在一次偷拍中遇到了女孩玛利亚，对她一见钟情。然而，玛利亚被一个邪教组织洗脑，悠必须拯救她。',
        'theme_analysis': '园子温最伟大的作品。这部近四小时的史诗融合了青春片、爱情片、动作片和宗教讽刺。影片探讨了爱、信仰、家庭和身份认同——在一个疯狂的世界中，爱是我们唯一的救赎。',
        'viewing_guide': '### 最佳环境\n需要预留充足时间（237分钟），但绝对值得。影片的节奏极其多变，从喜剧到悲剧再到动作片，毫无违和感。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['冰冷热带鱼', '庸才'],
        'sources': [],
    },
    '4bia': {
        'cn': '鬼4虐', 'en': '4bia', 'year': '2008',
        'director': '班庄·比辛达拿刚 / 柏德潘·王般 / Youngyooth Thongkonthun / Paween Purikitpanya', 'country': '泰国',
        'genre': '剧情 / 惊悚 / 恐怖', 'runtime': '120分钟', 'douban': '7.3', 'imdb': '6.6',
        'synopsis': '四个独立的恐怖故事：《鬼来电》——女孩收到已故朋友的短信；《阴阳棺》——情侣在空难遗骸旁露营；《中间人》——四个朋友去丛林露营讲鬼故事；《死亡航班》——空姐独自护送公主遗体回国。',
        'theme_analysis': '泰国恐怖片的里程碑。四个故事各有特色，从心理恐怖到超自然惊悚，展示了泰国恐怖电影的多样性。',
        'viewing_guide': '### 最佳环境\n推荐《鬼来电》和《死亡航班》两个故事。注意泰国恐怖片独特的佛教文化背景。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['鬼5虐', '鬼影'],
        'sources': [],
    },
    'pee-mak': {
        'cn': '鬼夫', 'en': 'Pee Mak', 'year': '2013',
        'director': '班庄·比辛达拿刚 (Banjong Pisanthanakun)', 'country': '泰国',
        'genre': '喜剧 / 恐怖 / 爱情', 'runtime': '115分钟', 'douban': '7.2', 'imdb': '7.3',
        'synopsis': '根据泰国著名民间传说改编。士兵麦克从战场归来，带着妻子娜克和儿子回到家乡。他的朋友们逐渐发现，娜克已经在难产中死去，而麦克因为深爱妻子而不愿接受这个事实。',
        'theme_analysis': '泰国影史票房最高的电影。班庄将恐怖和喜剧完美融合，创造了一个既搞笑又感人的爱情故事。影片对原版传说的改编——让麦克自己选择留下——赋予了故事新的情感深度。',
        'viewing_guide': '### 最佳环境\n轻松观看。注意影片的搞笑桥段——四个朋友试图揭露真相的过程充满了喜剧效果。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['鬼影', '灵媒'],
        'sources': [],
    },
    'nang-nak': {
        'cn': '鬼妻', 'en': 'Nang Nak', 'year': '1999',
        'director': '朗斯·尼美毕达 (Nonzee Nimibutr)', 'country': '泰国',
        'genre': '爱情 / 恐怖 / 战争', 'runtime': '100分钟', 'douban': '7.1', 'imdb': '6.4',
        'synopsis': '根据泰国最著名的民间传说改编。士兵马克从战场归来，不知道妻子娜克已经在难产中死去。娜克的幽灵继续照顾家庭，而邻居们一个接一个地离奇死亡。',
        'theme_analysis': '泰国最经典的鬼故事。影片将爱情和恐怖结合，娜克的幽灵不是恶意的——她只是太爱丈夫，不愿离开。这种"温柔"的恐怖是泰国鬼片的独特之处。',
        'viewing_guide': '### 最佳环境\n注意影片的摄影——湿润的绿色调创造了泰国乡村的神秘氛围。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼夫', '鬼宿舍'],
        'sources': [],
    },
    'dorm': {
        'cn': '鬼宿舍', 'en': 'Dorm', 'year': '2006',
        'director': 'Songyos Sugmakanan', 'country': '泰国',
        'genre': '剧情 / 恐怖', 'runtime': '110分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '12岁的男孩查特拉转学到一所寄宿学校，被分配到了一个闹鬼的宿舍。他逐渐与宿舍中的幽灵维钦成为了朋友，并帮助他完成未了的心愿。',
        'theme_analysis': '泰国恐怖片中少有的温情之作。影片将成长故事和鬼故事结合，探讨了友谊、死亡和记忆。',
        'viewing_guide': '### 最佳环境\n适合青少年观众。注意影片中的情感转折——最后的真相令人感动。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
        ],
        'related': ['鬼夫', '鬼影'],
        'sources': [],
    },
    'the-possessed': {
        'cn': '中邪', 'en': 'The Possessed', 'year': '2016',
        'director': '马凯', 'country': '中国',
        'genre': '恐怖 / 惊悚', 'runtime': '110分钟', 'douban': '6.8', 'imdb': '6.1',
        'synopsis': '两个大学生为了拍摄纪录片，来到山东农村记录"还人"仪式——一种当地民间的驱邪仪式。他们在拍摄过程中遭遇了一系列超自然现象，逐渐发现自己陷入了一场无法逃脱的恐怖之中。',
        'theme_analysis': '中国独立恐怖片的突破之作。马凯用极低的预算和伪纪录片形式，创造了令人窒息的恐怖氛围。影片对中国农村迷信文化的展现既真实又令人不安。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片的前半部分——看似普通的农村生活在逐渐积累紧张感。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
        ],
        'related': ['鬼影', '灵媒'],
        'sources': [],
    },
    'dr-jekyll-and-mr-hyde': {
        'cn': '化身博士', 'en': 'Dr. Jekyll and Mr. Hyde', 'year': '1931',
        'director': '鲁本·马莫利安 (Rouben Mamoulian)', 'country': '美国',
        'genre': '恐怖 / 科幻', 'runtime': '98分钟', 'douban': '7.8', 'imdb': '7.6',
        'synopsis': '善良的科学家杰基尔博士发明了一种药水，可以将人性中的善与恶分离。当他变成邪恶的海德先生时，他犯下了一系列罪行，却无法控制这种转变。',
        'theme_analysis': '罗伯特·路易斯·史蒂文森小说的经典改编。弗雷德里克·马奇的表演赢得了奥斯卡最佳男主角，他通过化妆和表演完美地展现了从杰基尔到海德的转变。',
        'viewing_guide': '### 最佳环境\n注意马奇的表演——从优雅的绅士到野蛮的怪物，完全不需要特效。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['科学怪人', '德古拉'],
        'sources': [],
    },
    'annihilation-serie': {
        'cn': '遗落的南境', 'en': 'Annihilation', 'year': '2018',
        'director': '亚历克斯·加兰 (Alex Garland)', 'country': '美国/英国',
        'genre': '剧情 / 科幻 / 惊悚', 'runtime': '115分钟', 'douban': '7.2', 'imdb': '6.8',
        'synopsis': '生物学家莉娜的丈夫从神秘的"闪光"区域回来后生命垂危。她加入了一支全女性科考队进入"闪光"，发现那里的生物在发生奇怪的变异。随着深入，队员们一个接一个地消失或变异。',
        'theme_analysis': '加兰用科幻恐怖探讨了自我毁灭和转变的主题。"闪光"不是一个敌人——它是一个镜子，反映了我们内心最深处的恐惧和欲望。结尾的"曼德尔鲍姆集"场景是影史最超现实的段落之一。',
        'viewing_guide': '### 最佳环境\n大屏幕，高音质。注意影片的配乐和音效——它们是恐怖氛围的核心组成部分。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['机械姬', '降临'],
        'sources': [],
    },
    'deranged': {
        'cn': '错乱', 'en': 'Deranged', 'year': '1974',
        'director': '艾伦·奥姆斯比 / Jeff Gillen', 'country': '美国/加拿大',
        'genre': '剧情 / 恐怖 / 惊悚', 'runtime': '84分钟', 'douban': '6.5', 'imdb': '6.3',
        'synopsis': '根据真实连环杀手艾德·盖恩的事迹改编。埃兹拉·科布在母亲去世后精神崩溃，开始盗墓和杀人，用尸体的皮肤制作衣服和面具。',
        'theme_analysis': '《德州电锯杀人狂》和《惊魂记》的灵感来源之一。虽然制作简陋，但影片对艾德·盖恩故事的直接呈现令人不安。',
        'viewing_guide': '### 最佳环境\n注意影片的纪录片风格——这是早期"真实犯罪"电影的尝试。',
        'platforms': [
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['德州电锯杀人狂', '惊魂记'],
        'sources': [],
    },
    'the-cave': {
        'cn': '洞穴', 'en': 'The Cave', 'year': '2005',
        'director': '布鲁斯·亨特 (Bruce Hunt)', 'country': '美国/德国/罗马尼亚',
        'genre': '动作 / 惊悚 / 恐怖 / 冒险', 'runtime': '97分钟', 'douban': '6.3', 'imdb': '5.1',
        'synopsis': '一组洞穴探险家在罗马尼亚的一个巨大地下洞穴中探索，发现了一种从未见过的生物。这些生物不仅适应了黑暗，还进化出了捕食人类的能力。',
        'theme_analysis': '《黑暗侵袭》的"好莱坞版"，虽然质量不如后者，但洞穴探险和怪物设计的元素依然令人印象深刻。',
        'viewing_guide': '### 最佳环境\n注意洞穴中的水下场景——影片的摄影在这些段落中最为出色。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['黑暗侵袭', '魔窟'],
        'sources': [],
    },
    'the-cave-us': {
        'cn': '魔窟', 'en': 'The Cave', 'year': '2005',
        'director': '布鲁斯·亨特 (Bruce Hunt)', 'country': '美国/德国/罗马尼亚',
        'genre': '动作 / 惊悚 / 恐怖 / 冒险', 'runtime': '97分钟', 'douban': '6.3', 'imdb': '5.1',
        'synopsis': '一组洞穴探险家在罗马尼亚的一个巨大地下洞穴中探索，发现了一种从未见过的生物。这些生物不仅适应了黑暗，还进化出了捕食人类的能力。',
        'theme_analysis': '《黑暗侵袭》的"好莱坞版"，虽然质量不如后者，但洞穴探险和怪物设计的元素依然令人印象深刻。',
        'viewing_guide': '### 最佳环境\n注意洞穴中的水下场景——影片的摄影在这些段落中最为出色。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['黑暗侵袭', '魔窟'],
        'sources': [],
    },
    'one-missed-call': {
        'cn': '鬼来电', 'en': 'One Missed Call', 'year': '2003',
        'director': '三池崇史 (Takashi Miike)', 'country': '日本',
        'genre': '恐怖 / 悬疑', 'runtime': '112分钟', 'douban': '6.5', 'imdb': '6.2',
        'synopsis': '大学生由美的好友响在接到自己未来的来电后离奇死亡。由美发现，每个收到"死亡预告"电话的人都会按照录音中的方式死去。她必须在时间耗尽前找出诅咒的源头。',
        'theme_analysis': '三池崇史对《午夜凶铃》公式的再创造。虽然不如《午夜凶铃》经典，但影片中的糖果从死者喉咙中出现的场景是日式恐怖最令人不安的画面之一。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意影片中的手机——在2003年，手机还是相对新奇的恐怖元素。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['午夜凶铃', '鬼影'],
        'sources': [],
    },
}

# Generate missing cards
print("Generating missing film cards v2...")
generated = 0
skipped = 0
errors = []

for title in master:
    if title in cn_to_slug:
        skipped += 1
        continue
    
    slug = SLUG_MAP.get(title)
    if not slug:
        slug = re.sub(r'[^a-z0-9\-]', '', title.lower().replace(' ', '-').replace('：', '-').replace('，', '-'))[:60]
        if not slug:
            import hashlib
            h = hashlib.md5(title.encode('utf-8')).hexdigest()[:8]
            slug = f"film-{h}"
    
    if slug in existing_slugs:
        print(f"  Skip (slug exists): {slug} -> {title}")
        skipped += 1
        continue
    
    data = FILM_DB.get(slug, {
        'cn': title,
        'en': title if re.match(r'^[A-Za-z]', title) else '待补充',
        'year': '待补充',
        'director': '待补充',
        'country': '待补充',
        'genre': '待补充',
        'runtime': '待补充',
        'douban': '待补充',
        'imdb': '待补充',
        'synopsis': '待补充',
        'theme_analysis': '待补充',
        'viewing_guide': '待补充',
        'platforms': [],
        'related': [],
        'sources': [],
    })
    
    data['slug'] = slug
    try:
        gfc.save_card(data)
        existing_slugs.add(slug)
        cn_to_slug[title] = slug
        generated += 1
    except Exception as e:
        errors.append((title, slug, str(e)))
        print(f"  ERROR: {title} ({slug}): {e}")

print(f"\nDone! Generated: {generated}, Skipped: {skipped}, Errors: {len(errors)}")
if errors:
    print("Errors:")
    for e in errors:
        print(f"  {e[0]} ({e[1]}): {e[2]}")
