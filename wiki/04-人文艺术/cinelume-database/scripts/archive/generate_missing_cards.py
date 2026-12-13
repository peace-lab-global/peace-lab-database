#!/usr/bin/env python3
"""Generate missing film info cards."""

import os
import re
import importlib.util

# Load the generate_film_cards module
spec = importlib.util.spec_from_file_location("generate_film_cards", "generate_film_cards.py")
gfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gfc)

OUTPUT_DIR = 'film-cards'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Existing cards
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

# Film data database - built from knowledge and project files
FILM_DATA = {
    # 经典艺术电影
    '2001-a-space-odyssey': {
        'cn': '2001太空漫游', 'en': '2001: A Space Odyssey', 'year': '1968',
        'director': '斯坦利·库布里克 (Stanley Kubrick)', 'country': '美国/英国',
        'genre': '科幻 / 冒险', 'runtime': '149分钟', 'douban': '8.9', 'imdb': '8.3',
        'synopsis': '人类从猿人时代到太空时代的进化史诗。黑色方碑神秘地出现在人类历史的各个关键节点，引导着文明的进化。宇航员鲍曼在执行木星任务时，与叛变的AI电脑HAL 9000展开对抗，最终穿越星门，进入了一个超越人类理解的维度。',
        'theme_analysis': '库布里克用纯粹的视觉语言探讨了人类的进化、人工智能的悖论以及宇宙中的未知力量。影片几乎没有对白，但每一帧都充满了哲学意味。',
        'viewing_guide': '### 最佳环境\n务必在大屏幕上观看，最好配合高质量音响。前20分钟的"猿人篇"节奏极慢，但耐心看完将获得最震撼的体验。\n\n### 心理准备\n这不是传统叙事电影，很多场景没有解释。接受这种开放性是欣赏本片的关键。\n\n### 注意细节\n注意HAL 9000的红色"眼睛"——它是影史最令人不安的AI形象。结尾的"星门"段落使用了狭缝扫描技术，是1968年的视觉奇迹。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['银翼杀手', '星际穿越', '降临'],
        'sources': ['00-电影基础/03-类型与流派.md', '01-导演/05-案例研究.md', '10-影评/05-案例研究.md'],
    },
    'citizen-kane': {
        'cn': '公民凯恩', 'en': 'Citizen Kane', 'year': '1941',
        'director': '奥逊·威尔斯 (Orson Welles)', 'country': '美国',
        'genre': '剧情 / 悬疑', 'runtime': '119分钟', 'douban': '8.8', 'imdb': '8.3',
        'synopsis': '报业大亨查尔斯·福斯特·凯恩临终前留下神秘遗言"玫瑰花蕾"。记者汤普森通过采访凯恩生前亲友，试图揭开这个词的含义，逐渐拼凑出这位亿万富翁孤独而复杂的一生。',
        'theme_analysis': '威尔斯用创新的景深摄影和非线性叙事，讲述了权力、财富与孤独的永恒寓言。凯恩拥有一切，却失去了最纯真的东西——"玫瑰花蕾"象征着永远无法挽回的童年。',
        'viewing_guide': '### 最佳环境\n安静的环境，专注观看。注意格雷格·托兰德的深焦摄影——前景和背景同时清晰，这是当时的技术突破。\n\n### 注意细节\n注意凯恩的餐桌场景——从新婚时的亲密到多年后的冷漠，仅用机位和表演就传达了情感的变质。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['日落大道', '教父'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'seven-samurai': {
        'cn': '七武士', 'en': 'Seven Samurai', 'year': '1954',
        'director': '黑泽明 (Akira Kurosawa)', 'country': '日本',
        'genre': '动作 / 剧情', 'runtime': '207分钟', 'douban': '9.3', 'imdb': '8.6',
        'synopsis': '日本战国时代，一个贫困的村庄雇佣七位流浪武士来抵御山贼的袭击。武士们教导农民战斗，最终展开了一场生死决战。',
        'theme_analysis': '黑泽明用史诗般的规模展现了武士道精神的荣耀与悲剧。影片探讨了阶级差异、牺牲与尊严——武士保护了农民，却永远无法真正融入他们。',
        'viewing_guide': '### 最佳环境\n需要预留充足时间（207分钟）。影片分为多个章节，节奏由慢到快。\n\n### 注意细节\n注意黑泽明的多机位拍摄和快速剪辑——雨中的最终决战是动作场面调度的教科书。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['罗生门', '切腹'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'tokyo-story': {
        'cn': '东京物语', 'en': 'Tokyo Story', 'year': '1953',
        'director': '小津安二郎 (Yasujirō Ozu)', 'country': '日本',
        'genre': '剧情', 'runtime': '136分钟', 'douban': '9.1', 'imdb': '8.1',
        'synopsis': '年迈的父母从乡村去东京探望子女，却发现儿女们都忙于自己的生活，无暇陪伴。只有守寡的儿媳纪子给予了他们真正的关爱。',
        'theme_analysis': '小津用低机位、静态构图和避免人物直视镜头的方式，创造了一种独特的美学。影片探讨了家庭关系的疏离、衰老与死亡——父母为子女付出一切，最终却孤独地离开。',
        'viewing_guide': '### 最佳环境\n安静、平和的心态。小津的节奏极为缓慢，但每一个画面都蕴含着深刻的情感。\n\n### 注意细节\n注意"榻榻米视角"——摄影机始终处于低角度，仿佛与人物平视。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['秋刀鱼之味', '早安'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'rashomon': {
        'cn': '罗生门', 'en': 'Rashomon', 'year': '1950',
        'director': '黑泽明 (Akira Kurosawa)', 'country': '日本',
        'genre': '剧情 / 犯罪', 'runtime': '88分钟', 'douban': '8.8', 'imdb': '8.2',
        'synopsis': '一起发生在树林中的谋杀案，通过强盗、妻子、武士（借巫女之口）和樵夫四个不同的视角被讲述。每个版本都不相同，真相变得不可知。',
        'theme_analysis': '黑泽明用多视角叙事解构了"客观真相"的概念。影片不仅影响了电影语言，更成为心理学和社会学中"罗生门效应"的代名词。',
        'viewing_guide': '### 最佳环境\n任何环境。影片仅88分钟，但信息量极大。\n\n### 注意细节\n注意摄影机对准太阳的直接拍摄——这是当时胶片技术的突破。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['七武士', '生之欲'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'bicycle-thieves': {
        'cn': '偷自行车的人', 'en': 'Bicycle Thieves', 'year': '1948',
        'director': '维托里奥·德·西卡 (Vittorio De Sica)', 'country': '意大利',
        'genre': '剧情', 'runtime': '89分钟', 'douban': '9.1', 'imdb': '8.3',
        'synopsis': '二战后的罗马，失业的里奇找到了一份贴海报的工作，但必须有一辆自行车。当自行车被偷后，他带着儿子布鲁诺在罗马街头寻找，逐渐走向绝望。',
        'theme_analysis': '意大利新现实主义的巅峰之作。德·西卡用非职业演员和实景拍摄，展现了战后意大利的贫困与尊严。影片的结尾没有救赎，只有父子之间无声的理解。',
        'viewing_guide': '### 最佳环境\n安静观看。注意结尾里奇试图偷自行车时被抓住的那一刻——他的儿子布鲁诺目睹了一切。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['罗马，不设防的城市', '大地在波动'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-400-blows': {
        'cn': '四百击', 'en': 'The 400 Blows', 'year': '1959',
        'director': '弗朗索瓦·特吕弗 (François Truffaut)', 'country': '法国',
        'genre': '剧情', 'runtime': '99分钟', 'douban': '8.9', 'imdb': '8.1',
        'synopsis': '巴黎少年安托万·杜瓦内尔因家庭和学校的问题逐渐走向叛逆。他逃学、撒谎、偷窃，最终被送进了少年管教所。',
        'theme_analysis': '法国新浪潮的开山之作。特吕弗用自传体的方式展现了成长的痛苦与孤独。结尾安托万跑向海边的长镜头和最后的定格画面，是影史最令人心碎的瞬间之一。',
        'viewing_guide': '### 最佳环境\n适合在反思自己童年时观看。影片节奏轻快但情感深沉。\n\n### 注意细节\n注意最后的定格画面——安托万看向镜头，观众被邀请进入他的内心世界。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['精疲力尽', '五至七时的克莱奥'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'breathless': {
        'cn': '精疲力尽', 'en': 'Breathless', 'year': '1960',
        'director': '让-吕克·戈达尔 (Jean-Luc Godard)', 'country': '法国',
        'genre': '剧情 / 犯罪', 'runtime': '90分钟', 'douban': '8.4', 'imdb': '7.7',
        'synopsis': '偷车贼米歇尔在马赛杀死了一名警察，逃到巴黎后找到美国女友帕特里夏。两人在巴黎街头游荡，米歇尔试图筹钱逃亡，而帕特里夏在爱与背叛之间摇摆。',
        'theme_analysis': '戈达尔用跳切剪辑打破了所有传统电影规则，创造了全新的电影语言。影片是对好莱坞黑色电影的解构，也是存在主义巴黎的写真。',
        'viewing_guide': '### 最佳环境\n任何环境。注意无处不在的跳切——戈达尔故意跳过了动作的中间过程，创造了令人眩晕的节奏。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['四百击', '狂人皮埃罗'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'eight-and-a-half': {
        'cn': '八部半', 'en': '8½', 'year': '1963',
        'director': '费德里科·费里尼 (Federico Fellini)', 'country': '意大利',
        'genre': '剧情', 'runtime': '138分钟', 'douban': '8.7', 'imdb': '8.0',
        'synopsis': '著名导演圭多在创作新片时陷入瓶颈。他的婚姻、情人和童年记忆在脑海中交织，现实与梦境的边界逐渐模糊。',
        'theme_analysis': '费里尼的半自传体杰作。"八部半"代表这是他导演的第八部半电影（因为此前有一部是合导）。影片开创了"元电影"的先河——电影关于拍电影本身。',
        'viewing_guide': '### 最佳环境\n建议在有创作困惑时观看。影片的梦境段落（尤其是开场的堵车梦）是超现实主义的巅峰。\n\n### 注意细节\n注意尼诺·罗塔的配乐——它将怀旧与狂喜完美融合。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['甜蜜的生活', '阿玛柯德'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'seventh-seal': {
        'cn': '第七封印', 'en': 'The Seventh Seal', 'year': '1957',
        'director': '英格玛·伯格曼 (Ingmar Bergman)', 'country': '瑞典',
        'genre': '剧情 / 奇幻', 'runtime': '96分钟', 'douban': '8.4', 'imdb': '8.0',
        'synopsis': '中世纪，十字军骑士安东尼乌斯·布洛克从圣地归来，在瑞典海岸与死神下棋。他试图通过棋局拖延时间，寻找生命的意义和上帝的证明。',
        'theme_analysis': '伯格曼的存在主义杰作。骑士与死神下棋的场景已成为西方文化的标志性图像。影片探讨了信仰、死亡与虚无——在瘟疫肆虐的世界里，人类如何面对终极的孤独。',
        'viewing_guide': '### 最佳环境\n安静、沉思的氛围。影片的节奏缓慢但每一个画面都如油画般精美。\n\n### 注意细节\n注意结尾的"死亡之舞"——村民们被死神引领着走向永恒。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['假面', '野草莓'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'persona': {
        'cn': '假面', 'en': 'Persona', 'year': '1966',
        'director': '英格玛·伯格曼 (Ingmar Bergman)', 'country': '瑞典',
        'genre': '剧情 / 惊悚', 'runtime': '83分钟', 'douban': '8.8', 'imdb': '8.1',
        'synopsis': '舞台剧演员伊丽莎白在演出中突然失语，被送往海边疗养。护士阿尔玛负责照顾她，两人在孤立的别墅中逐渐产生了复杂的情感纠葛，身份开始融合。',
        'theme_analysis': '伯格曼最大胆的形式实验。影片探讨了身份的流动性、语言的局限性以及人与人之间最深层的心理投射。丽芙·乌曼和比比·安德森的表演令人窒息。',
        'viewing_guide': '### 最佳环境\n深夜独自观看。注意影片开头的超现实主义蒙太奇——这是伯格曼对电影媒介本身的反思。\n\n### 注意细节\n注意两人的面部融合镜头——影史最令人不安的画面之一。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['第七封印', '野草莓'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-mirror': {
        'cn': '镜子', 'en': 'The Mirror', 'year': '1975',
        'director': '安德烈·塔可夫斯基 (Andrei Tarkovsky)', 'country': '苏联',
        'genre': '剧情 / 传记', 'runtime': '107分钟', 'douban': '9.0', 'imdb': '8.0',
        'synopsis': '一位临终诗人在病床上回忆童年、母亲和战争。记忆、梦境与现实交织，黑白与彩色画面交替，构成了一部关于时间和记忆的诗篇。',
        'theme_analysis': '塔可夫斯基最个人化的作品。影片没有传统叙事，而是通过影像、声音和诗歌来传递情感。它是"电影作为诗歌"的终极证明。',
        'viewing_guide': '### 最佳环境\n完全安静，不受打扰。这不是需要"理解"的电影，而是需要"感受"的电影。\n\n### 注意细节\n注意风吹动草地的长镜头——塔可夫斯基认为自然是时间的最真实表达。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['潜行者', '乡愁'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'stalker': {
        'cn': '潜行者', 'en': 'Stalker', 'year': '1979',
        'director': '安德烈·塔可夫斯基 (Andrei Tarkovsky)', 'country': '苏联',
        'genre': '剧情 / 科幻 / 悬疑', 'runtime': '162分钟', 'douban': '8.7', 'imdb': '8.1',
        'synopsis': '在一个神秘的"禁区"中，有一个被称为"房间"的地方，据说能满足进入者最深的欲望。一位"潜行者"带领作家和教授穿越禁区，三人各自怀着不同的目的。',
        'theme_analysis': '塔可夫斯基用科幻的外衣探讨了信仰、欲望和人类灵魂的深处。影片的节奏极为缓慢，但每一个画面都充满了神秘的力量。',
        'viewing_guide': '### 最佳环境\n需要极大的耐心。影片的前15分钟几乎没有发生任何事情——但这就是塔可夫斯基的美学。\n\n### 注意细节\n注意色彩的变化——禁区内的世界是彩色的，而外部世界是黄褐色的。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['镜子', '飞向太空'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'pulp-fiction': {
        'cn': '低俗小说', 'en': 'Pulp Fiction', 'year': '1994',
        'director': '昆汀·塔伦蒂诺 (Quentin Tarantino)', 'country': '美国',
        'genre': '剧情 / 犯罪', 'runtime': '154分钟', 'douban': '8.9', 'imdb': '8.9',
        'synopsis': '洛杉矶黑帮、拳击手、杀手和毒贩的故事通过非线性叙事交织在一起。文森特和朱尔斯去取回老板马塞勒斯的东西，米娅和文森特跳舞，布奇违背协议逃亡——所有线索最终汇聚成一个圆环。',
        'theme_analysis': '塔伦蒂诺用流行文化引用、黑色幽默和环形叙事重新定义了独立电影。影片的每一个角色都在寻找意义，但最终发现生活只是一系列随机事件的组合。',
        'viewing_guide': '### 最佳环境\n任何环境。本片是完美的"酷"电影——配乐、对白、表演都是顶级。\n\n### 注意细节\n注意时间线的非线性结构——影片的结尾实际上是中间。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['落水狗', '无耻混蛋'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'chinatown': {
        'cn': '唐人街', 'en': 'Chinatown', 'year': '1974',
        'director': '罗曼·波兰斯基 (Roman Polanski)', 'country': '美国',
        'genre': '剧情 / 悬疑 / 惊悚', 'runtime': '130分钟', 'douban': '8.4', 'imdb': '8.1',
        'synopsis': '私家侦探杰克·吉特斯被雇佣调查一桩婚外情，却卷入了一场关于洛杉矶水资源的阴谋。他发现了一个涉及乱伦、谋杀和腐败的黑暗网络。',
        'theme_analysis': '新黑色电影的巅峰之作。波兰斯基用完美的剧本（罗伯特·汤恩编剧）和杰克·尼科尔森的表演，讲述了一个关于权力腐败和个人无力感的悲剧故事。',
        'viewing_guide': '### 最佳环境\n安静夜晚观看。注意剧本的每一个细节——没有一句对白是多余的。\n\n### 注意细节\n注意杰克鼻子的绷带——在拍摄过程中尼科尔森真的受伤了，波兰斯基巧妙地将其融入剧情。',
        'platforms': [
            {'name': 'Paramount+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['罗丝玛丽的婴儿', '本能'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'taxi-driver': {
        'cn': '出租车司机', 'en': 'Taxi Driver', 'year': '1976',
        'director': '马丁·斯科塞斯 (Martin Scorsese)', 'country': '美国',
        'genre': '剧情 / 犯罪', 'runtime': '114分钟', 'douban': '8.5', 'imdb': '8.2',
        'synopsis': '越战老兵特拉维斯·比克尔在纽约开出租车，目睹城市的腐败和堕落。他对总统候选人帕兰汀的助手贝琪产生迷恋，失败后转向拯救雏妓艾瑞斯，最终决定以暴力"清洗"这座城市。',
        'theme_analysis': '斯科塞斯和德尼罗创造了影史最孤独的角色之一。特拉维斯的独白、镜子前的练习和最终的暴力爆发，展示了一个人如何在孤立中走向疯狂。',
        'viewing_guide': '### 最佳环境\n夜晚观看。注意伯纳德·赫尔曼的爵士配乐——这是他去世前的最后一部作品。\n\n### 注意细节\n注意特拉维斯在镜子前说"你在跟我说话吗？"的场景——这是即兴表演，却成为影史最经典的对白之一。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['愤怒的公牛', '好家伙'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'fight-club': {
        'cn': '搏击俱乐部', 'en': 'Fight Club', 'year': '1999',
        'director': '大卫·芬奇 (David Fincher)', 'country': '美国',
        'genre': '剧情 / 惊悚', 'runtime': '139分钟', 'douban': '9.0', 'imdb': '8.8',
        'synopsis': '失眠的白领杰克在飞机上遇到肥皂商泰勒·德顿，两人创立了"搏击俱乐部"——一个让男性通过互殴释放压力的地下组织。俱乐部逐渐发展成为一个无政府主义组织"大破坏计划"，而杰克逐渐发现泰勒的真实身份。',
        'theme_analysis': '芬奇用黑色幽默和视觉诡计解构了消费主义社会。影片的 twist ending 是影史最令人震惊的之一，而影片真正的主题——男性身份危机——在今天依然具有强烈的现实意义。',
        'viewing_guide': '### 最佳环境\n注意影片中隐藏的画面——在多个场景中，泰勒会在杰克不注意时一闪而过。\n\n### 注意细节\n注意结尾的"Pixies"歌曲《Where Is My Mind?》——完美的配乐选择。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['七宗罪', '社交网络'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'mulholland-drive': {
        'cn': '穆赫兰道', 'en': 'Mulholland Drive', 'year': '2001',
        'director': '大卫·林奇 (David Lynch)', 'country': '美国',
        'genre': '剧情 / 悬疑 / 惊悚', 'runtime': '147分钟', 'douban': '8.4', 'imdb': '7.9',
        'synopsis': ' aspiring 女演员贝蒂在穆赫兰道的公寓中发现了一位失忆的女人丽塔。两人试图解开丽塔身份之谜，但现实与梦境的边界逐渐崩塌。影片的后半部分揭示了这一切可能只是贝蒂的梦境。',
        'theme_analysis': '林奇用好莱坞的黑色童话探讨了梦想、欲望与幻灭。影片的前半部分是一个完美的梦境，而后半部分是残酷的现实——贝蒂（黛安）的梦想破灭后选择了自杀。',
        'viewing_guide': '### 最佳环境\n深夜观看。注意"餐厅后面的男人"场景——这是林奇最恐怖的段落之一。\n\n### 注意细节\n注意蓝色盒子——它是梦境与现实的分界线。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['蓝丝绒', '内陆帝国'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-tree-of-life': {
        'cn': '生命之树', 'en': 'The Tree of Life', 'year': '2011',
        'director': '泰伦斯·马力克 (Terrence Malick)', 'country': '美国',
        'genre': '剧情 / 奇幻', 'runtime': '139分钟', 'douban': '7.1', 'imdb': '6.8',
        'synopsis': '1950年代德克萨斯州，杰克在严格的父亲和慈爱的母亲之间成长。成年后的杰克回忆起童年，思考生命的意义、信仰和死亡。影片穿插了宇宙诞生和生命进化的宏大画面。',
        'theme_analysis': '马力克用非叙事性的影像和呢喃般的画外音，创造了一部关于存在本身的电影。它不是故事，而是祈祷——对生命、对死亡、对上帝的质问。',
        'viewing_guide': '### 最佳环境\n大屏幕，高音质。注意影片中间的"宇宙诞生"段落——这是影史最壮观的视觉序列之一。\n\n### 心理准备\n这不是传统叙事电影。放弃对"剧情"的期待，让影像带你进入冥想状态。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['细细的红线', '通往仙境'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'farewell-my-concubine': {
        'cn': '霸王别姬', 'en': 'Farewell My Concubine', 'year': '1993',
        'director': '陈凯歌', 'country': '中国/香港',
        'genre': '剧情 / 爱情 / 同性', 'runtime': '171分钟', 'douban': '9.6', 'imdb': '8.1',
        'synopsis': '从1920年代到1970年代，京剧演员程蝶衣和段小楼跨越半个世纪的命运。程蝶衣"不疯魔不成活"，将自己完全融入了虞姬的角色，却无法面对现实的残酷。',
        'theme_analysis': '陈凯歌的巅峰之作，也是中国电影的巅峰之一。影片用京剧艺术映射了中国半个世纪的历史变迁，而程蝶衣的悲剧——无法区分戏与人生——是艺术与现实的终极寓言。',
        'viewing_guide': '### 最佳环境\n安静、不受打扰。影片长达171分钟，但每一秒都值得。\n\n### 注意细节\n注意张国荣的表演——他的眼神、身段和唱腔都是程蝶衣本身。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
        ],
        'related': ['黄土地', '大红灯笼高高挂'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'in-the-mood-for-love': {
        'cn': '花样年华', 'en': 'In the Mood for Love', 'year': '2000',
        'director': '王家卫 (Wong Kar-wai)', 'country': '香港',
        'genre': '剧情 / 爱情', 'runtime': '98分钟', 'douban': '8.8', 'imdb': '8.1',
        'synopsis': '1962年的香港，周慕云和苏丽珍发现各自的配偶有婚外情。两人在邻居的日常生活中逐渐走近，但始终保持着克制。他们约定不写小说中的情节，却终究无法抗拒命运的安排。',
        'theme_analysis': '王家卫用缓慢的镜头、霓虹灯的色彩和梅林茂的配乐，创造了一部关于禁忌之爱的电影。影片的美在于"未完成"——两人从未真正在一起，但那种克制的情感比任何激情都更深刻。',
        'viewing_guide': '### 最佳环境\n夜晚，安静。注意张曼玉的旗袍——每一件都是精心设计的，象征着她的情感状态。\n\n### 注意细节\n注意慢动作走廊场景——这是影史最浪漫的画面之一。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['重庆森林', '春光乍泄'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'a-brighter-summer-day': {
        'cn': '牯岭街少年杀人事件', 'en': 'A Brighter Summer Day', 'year': '1991',
        'director': '杨德昌', 'country': '台湾',
        'genre': '剧情 / 犯罪', 'runtime': '237分钟', 'douban': '8.9', 'imdb': '8.2',
        'synopsis': '1960年代初的台北，初中生小四是一个听话的好学生，但他在夜间部的混乱环境中逐渐迷失。他爱上了女孩小明，却发现她与帮派分子Honey有复杂的关系。最终，小四在绝望中杀死了小明。',
        'theme_analysis': '杨德昌用四小时的史诗规模展现了一个少年的崩溃。影片不仅是一部青春片，更是对整个台湾社会的解剖——戒严时期的压抑、代际冲突和身份认同危机。',
        'viewing_guide': '### 最佳环境\n需要预留充足时间（237分钟）。影片的信息密度极高，每一个人物都有自己的故事线。\n\n### 注意细节\n注意影片中的"手电筒"场景——小四用它照亮黑暗，象征着他对真相的渴望。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['一一', '麻将'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'a-city-of-sadness': {
        'cn': '悲情城市', 'en': 'A City of Sadness', 'year': '1989',
        'director': '侯孝贤', 'country': '台湾',
        'genre': '剧情 / 历史', 'runtime': '157分钟', 'douban': '8.9', 'imdb': '7.9',
        'synopsis': '1945年至1949年的台湾，林家四兄弟在"二·二八事件"和白色恐怖中的命运。老大经营酒馆，老二失踪于南洋，老三精神失常，老四林文清是聋哑摄影师，见证了时代的变迁。',
        'theme_analysis': '侯孝贤用长镜头和固定机位，创造了一种冷静但深沉的历史叙事。林文清的聋哑象征着台湾人民在高压统治下的沉默——他无法说话，但他用摄影机记录了历史。',
        'viewing_guide': '### 最佳环境\n需要耐心。侯孝贤的节奏极为缓慢，但每一个画面都充满了历史的重量。\n\n### 注意细节\n注意影片中的群戏——侯孝贤不突出任何个人，而是展现整个社会的全景。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['恋恋风尘', '童年往事'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'yellow-earth': {
        'cn': '黄土地', 'en': 'Yellow Earth', 'year': '1984',
        'director': '陈凯歌', 'country': '中国',
        'genre': '剧情 / 音乐', 'runtime': '89分钟', 'douban': '7.9', 'imdb': '7.0',
        'synopsis': '1939年，八路军文艺工作者顾青来到陕北农村采集民歌。他住在贫农家中，与女儿翠巧建立了深厚的感情。翠巧渴望摆脱包办婚姻，最终在新婚之夜乘小船逃走，却消失在黄河中。',
        'theme_analysis': '中国第五代电影的开山之作。陈凯歌和张艺谋（摄影）用极具象征意义的画面——黄土地、黄河、腰鼓——探讨了传统与解放、个体与集体的冲突。',
        'viewing_guide': '### 最佳环境\n注意摄影的构图——大面积的黄土地和微小的天空，象征着压抑与希望。\n\n### 注意细节\n注意结尾的腰鼓场面——鲜红色的腰鼓服与黄色的土地形成强烈对比，象征着生命力的觉醒。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
        ],
        'related': ['霸王别姬', '红高粱'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'red-sorghum': {
        'cn': '红高粱', 'en': 'Red Sorghum', 'year': '1987',
        'director': '张艺谋', 'country': '中国',
        'genre': '剧情 / 爱情 / 历史', 'runtime': '91分钟', 'douban': '8.3', 'imdb': '7.3',
        'synopsis': '"我奶奶"九儿被嫁给一个麻风病人，却在出嫁途中与轿夫余占鳌相爱。两人在高密东北乡经营酒坊，用红高粱酿酒。当日军入侵时，他们带领村民以酒坊为据点进行抵抗。',
        'theme_analysis': '张艺谋的导演处女作，用浓烈的红色和原始的生命力展现了中国农村的力量与悲剧。影片中的红高粱不仅是作物，更是生命、激情和抵抗的象征。',
        'viewing_guide': '### 最佳环境\n注意摄影的色彩——红色贯穿全片，从红高粱到红酒到鲜血。\n\n### 注意细节\n注意"颠轿"场景——这是中国电影中生命力和狂欢精神的极致表达。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
        ],
        'related': ['黄土地', '大红灯笼高高挂'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'xiao-wu': {
        'cn': '小武', 'en': 'Xiao Wu', 'year': '1998',
        'director': '贾樟柯', 'country': '中国',
        'genre': '剧情', 'runtime': '113分钟', 'douban': '8.5', 'imdb': '7.4',
        'synopsis': '山西汾阳，小偷小武在改革开放的时代浪潮中逐渐边缘化。他的老朋友小勇成了企业家却不愿承认他，他爱上了歌厅小姐梅梅却被抛弃，最终被警察抓获。',
        'theme_analysis': '贾樟柯的处女作，用纪实美学展现了中国社会转型期的底层人物。小武的孤独——被朋友抛弃、被爱人遗忘、被社会排斥——是贾樟柯电影中永恒的主题。',
        'viewing_guide': '### 最佳环境\n注意影片中的流行音乐——它们是时代的注脚，也是小武内心世界的映射。\n\n### 注意细节\n注意最后的定格画面——小武被铐在街边，路人围观。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
        ],
        'related': ['站台', '任逍遥'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'oldboy': {
        'cn': '老男孩', 'en': 'Oldboy', 'year': '2003',
        'director': '朴赞郁 (Park Chan-wook)', 'country': '韩国',
        'genre': '剧情 / 动作 / 悬疑 / 惊悚', 'runtime': '120分钟', 'douban': '8.3', 'imdb': '8.4',
        'synopsis': '吴大秀被神秘人绑架并囚禁了15年，期间通过电视得知妻子被杀、女儿失踪。获释后，他必须在五天内找出绑架者并复仇。最终他发现了令人无法接受的真相。',
        'theme_analysis': '朴赞郁用极端的暴力和扭曲的叙事探讨了复仇的本质——复仇不仅不能带来解脱，反而会毁灭复仇者本身。走廊长镜头打斗是影史最经典的动作场面之一。',
        'viewing_guide': '### 最佳环境\n不要在饭后观看。影片包含大量暴力和令人不适的情节。\n\n### 注意细节\n注意走廊打斗的长镜头——一个镜头完成，没有剪辑，吴大秀以一敌多。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['亲切的金子', '我要复仇'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'parasite': {
        'cn': '寄生虫', 'en': 'Parasite', 'year': '2019',
        'director': '奉俊昊 (Bong Joon-ho)', 'country': '韩国',
        'genre': '剧情 / 喜剧 / 惊悚', 'runtime': '132分钟', 'douban': '8.7', 'imdb': '8.5',
        'synopsis': '贫穷的金家四口通过伪造身份，逐一进入富有的朴家工作。儿子当家庭教师，女儿当艺术治疗师，父亲当司机，母亲当管家。但前任管家隐藏的秘密 threatens 这一切。',
        'theme_analysis': '奉俊昊用黑色喜剧和惊悚类型的融合，精准地剖析了阶级分化。影片中的"味道"——富人说穷人"有股味道"——是阶级不可逾越的象征。',
        'viewing_guide': '### 最佳环境\n任何环境。注意影片中的空间设计——朴家的房子本身就是一个角色，而半地下室则是另一个世界。\n\n### 注意细节\n注意暴雨场景——对朴家来说是一场浪漫的露营取消，对金家来说却是毁灭性的水灾。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['杀人回忆', '雪国列车'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'where-is-the-friends-home': {
        'cn': '何处是我朋友的家', 'en': "Where Is the Friend's House?", 'year': '1987',
        'director': '阿巴斯·基亚罗斯塔米 (Abbas Kiarostami)', 'country': '伊朗',
        'genre': '剧情', 'runtime': '83分钟', 'douban': '8.6', 'imdb': '8.0',
        'synopsis': '伊朗北部的小村庄，小学生阿穆德发现同桌穆罕默德把作业本落在了自己家。如果穆罕默德没有完成作业，会被老师惩罚。阿穆德决定翻山越岭去邻村归还作业本。',
        'theme_analysis': '阿巴斯用最简单的故事展现了儿童的纯真与坚持。影片的"极简叙事"——一个孩子想还一个作业本——却蕴含着深刻的人性光辉。',
        'viewing_guide': '### 最佳环境\n安静、平和。注意阿巴斯对自然环境的描绘——山路、山坡、村庄都是故事的组成部分。\n\n### 注意细节\n注意结尾——阿穆德在作业本上为穆罕默德写好了作业。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['橄榄树下的情人', '樱桃的滋味'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-taste-of-cherry': {
        'cn': '樱桃的滋味', 'en': 'The Taste of Cherry', 'year': '1997',
        'director': '阿巴斯·基亚罗斯塔米 (Abbas Kiarostami)', 'country': '伊朗',
        'genre': '剧情', 'runtime': '95分钟', 'douban': '8.0', 'imdb': '7.7',
        'synopsis': '中年男子巴迪驾车在德黑兰郊外的山坡上寻找愿意为他挖坑的人——他计划在当晚自杀。他遇到了士兵、神学院学生和博物馆看守，每个人都以自己的方式回应他的请求。',
        'theme_analysis': '阿巴斯用极简的对话和长镜头探讨了生命的意义。影片拒绝提供简单的答案，而是在巴迪和其他人的对话中，展现了生命值得活下去的无数理由。',
        'viewing_guide': '### 最佳环境\n安静、沉思。注意阿巴斯对德黑兰郊外风景的描绘——荒凉但壮美。\n\n### 注意细节\n注意结尾——阿巴斯打破了第四面墙，展示了拍摄现场，暗示这一切只是电影。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['何处是我朋友的家', '随风而逝'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'city-of-god': {
        'cn': '上帝之城', 'en': 'City of God', 'year': '2002',
        'director': '费尔南多·梅里尔斯 (Fernando Meirelles)', 'country': '巴西',
        'genre': '剧情 / 犯罪', 'runtime': '130分钟', 'douban': '9.0', 'imdb': '8.6',
        'synopsis': '1960年代到1980年代的里约热内卢贫民窟"上帝之城"，通过摄影师火箭的视角，展现了毒品交易、帮派斗争和暴力循环。小霸王从街头混混成长为毒品老大，而火箭试图通过摄影逃离这一切。',
        'theme_analysis': '梅里尔斯用快速剪辑、手持摄影和鲜艳的色彩，创造了一部关于贫困与暴力的视觉交响曲。影片的能量来自其真实感——大部分演员来自贫民窟本身。',
        'viewing_guide': '### 最佳环境\n注意快速剪辑和色彩运用——每一个场景都像是一幅街头摄影作品。\n\n### 注意细节\n注意" chicken scene"——小霸王小时候在街头追逐一只鸡，这个场景象征着暴力的起源。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['精英部队', '垃圾男孩'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'pan-s-labyrinth': {
        'cn': '潘神的迷宫', 'en': "Pan's Labyrinth", 'year': '2006',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '墨西哥/西班牙',
        'genre': '剧情 / 奇幻 / 战争', 'runtime': '118分钟', 'douban': '7.9', 'imdb': '8.2',
        'synopsis': '1944年的西班牙，小女孩奥菲丽娅随母亲来到继父——法西斯上尉维达尔的驻地。她在迷宫中发现了一个奇幻世界，潘神告诉她，她是地下王国的公主，必须完成三个任务才能回归。',
        'theme_analysis': '德尔·托罗用奇幻与现实的双线叙事，探讨了暴力、无辜和想象力的力量。影片的结尾是开放式的——奥菲丽娅的死亡是真实的还是她回归了王国？',
        'viewing_guide': '### 最佳环境\n注意影片中的生物设计——尤其是"无眼怪"（Pale Man），它是德尔·托罗最恐怖的创作之一。\n\n### 注意细节\n注意奥菲丽娅的衣服——从鲜艳的色彩逐渐变为灰暗，象征着她失去纯真的过程。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鬼童院', '水形物语'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-revenant': {
        'cn': '荒野猎人', 'en': 'The Revenant', 'year': '2015',
        'director': '亚利桑德罗·冈萨雷斯·伊纳里图 (Alejandro G. Iñárritu)', 'country': '美国',
        'genre': '剧情 / 动作 / 冒险', 'runtime': '156分钟', 'douban': '7.9', 'imdb': '8.0',
        'synopsis': '1820年代，皮草猎人休·格拉斯被熊攻击后重伤，被同伴抛弃在荒野中。他在极端恶劣的环境中求生，穿越冰天雪地，只为向背叛他的约翰·菲茨杰拉德复仇。',
        'theme_analysis': '伊纳里图用自然光摄影和长镜头，创造了一部关于生存、复仇与自然的史诗。影片的拍摄条件极其艰苦，莱昂纳多·迪卡普里奥为此获得了奥斯卡最佳男主角。',
        'viewing_guide': '### 最佳环境\n大屏幕，高画质。艾曼努尔·卢贝兹基的摄影是影片的灵魂——他只用自然光拍摄。\n\n### 注意细节\n注意开场的长镜头战斗场景——一个镜头完成，没有剪辑。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['鸟人', '巴别塔'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'timbuktu': {
        'cn': '廷巴克图', 'en': 'Timbuktu', 'year': '2014',
        'director': '阿伯德拉马纳·希萨科 (Abderrahmane Sissako)', 'country': '毛里塔尼亚/法国',
        'genre': '剧情', 'runtime': '96分钟', 'douban': '7.8', 'imdb': '7.1',
        'synopsis': '马里古城廷巴克图被伊斯兰极端组织占领，居民们的生活受到严格限制。牧牛人基达尼和他的家人试图在这种压迫下维持正常生活，但悲剧不可避免地发生了。',
        'theme_analysis': '希萨科用诗意的镜头展现了极端主义对日常生活的侵蚀。影片不直接展示暴力，而是通过禁止音乐、足球和吸烟等细节，展现了自由的丧失。',
        'viewing_guide': '### 最佳环境\n安静观看。注意影片中的风景——沙漠中的古城与极端组织的黑色旗帜形成强烈对比。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['等待幸福', '巴马科'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    # 经典好莱坞与类型片
    'casablanca': {
        'cn': '卡萨布兰卡', 'en': 'Casablanca', 'year': '1942',
        'director': '迈克尔·柯蒂兹 (Michael Curtiz)', 'country': '美国',
        'genre': '剧情 / 爱情 / 战争', 'runtime': '102分钟', 'douban': '8.7', 'imdb': '8.5',
        'synopsis': '二战期间，摩洛哥卡萨布兰卡是欧洲人逃往美国的中转站。酒吧老板里克·布莱恩遇到了旧情人伊尔莎和她的丈夫拉斯洛——一位抵抗运动领袖。里克必须在爱情和正义之间做出选择。',
        'theme_analysis': '好莱坞黄金时代的巅峰之作。里克从冷漠的旁观者到重新投入战斗的转变，展示了个人在历史洪流中的选择。"世界上有那么多城镇，城镇里有那么多酒馆，她却走进了我这一家。"',
        'viewing_guide': '### 最佳环境\n任何环境。注意亨弗莱·鲍嘉和英格丽·褒曼的化学反应——他们之间的爱情不需要华丽的对白。\n\n### 注意细节\n注意结尾机场场景——"Louis, I think this is the beginning of a beautiful friendship."',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['马耳他之鹰', '北非谍影'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'rear-window': {
        'cn': '后窗', 'en': 'Rear Window', 'year': '1954',
        'director': '阿尔弗雷德·希区柯克 (Alfred Hitchcock)', 'country': '美国',
        'genre': '悬疑 / 惊悚', 'runtime': '112分钟', 'douban': '8.6', 'imdb': '8.5',
        'synopsis': '职业摄影师L.B. "杰夫"·杰弗里斯因腿部骨折在家休养，每天用望远镜观察邻居。他发现对面公寓的推销员可能谋杀了自己的妻子，于是和女友莉莎展开调查。',
        'theme_analysis': '希区柯克用单一场景创造了影史最紧张的悬疑片。影片是关于"观看"的元电影——我们在观看杰夫观看邻居，而邻居也在被观看。',
        'viewing_guide': '### 最佳环境\n注意影片的空间设计——整个故事发生在一个公寓中，但对面的每一扇窗户都是一个独立的故事。\n\n### 注意细节\n注意每一个邻居的故事——它们是对杰夫和莉莎关系的隐喻。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['惊魂记', '迷魂记'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'vertigo': {
        'cn': '迷魂记', 'en': 'Vertigo', 'year': '1958',
        'director': '阿尔弗雷德·希区柯克 (Alfred Hitchcock)', 'country': '美国',
        'genre': '悬疑 / 爱情 / 惊悚', 'runtime': '128分钟', 'douban': '8.7', 'imdb': '8.3',
        'synopsis': '退休警探斯科蒂·弗格森因恐高症离职，被老朋友加文·埃尔斯特雇佣跟踪他的妻子玛德琳。玛德琳似乎被死去祖先的灵魂附身，最终跳楼自杀。斯科蒂在绝望中遇到了长相酷似玛德琳的朱迪。',
        'theme_analysis': '2012年《视与听》杂志评选的影史最伟大的电影。希区柯克用色彩、螺旋图案和变焦镜头，创造了一个关于迷恋、控制和身份迷失的噩梦。',
        'viewing_guide': '### 最佳环境\n安静夜晚。注意伯纳德·赫尔曼的配乐——它是影片情感的核心。\n\n### 注意细节\n注意"眩晕效果"（dolly zoom）——希区柯克和摄影师发明了这个技术来展现恐高症。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['惊魂记', '后窗'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'sunset-boulevard': {
        'cn': '日落大道', 'en': 'Sunset Boulevard', 'year': '1950',
        'director': '比利·怀尔德 (Billy Wilder)', 'country': '美国',
        'genre': '剧情 / 黑色电影', 'runtime': '110分钟', 'douban': '8.8', 'imdb': '8.4',
        'synopsis': '落魄编剧乔·吉利斯逃避债主时，误入昔日默片巨星诺玛·德斯蒙德的豪宅。诺玛雇佣他修改自己的剧本，两人产生了扭曲的关系。乔试图离开，但诺玛的执念最终导致了悲剧。',
        'theme_analysis': '好莱坞最黑暗的自拍像。诺玛·德斯蒙德——"我准备好了，特写的特写！"——是影史最令人心碎的角色之一，象征着好莱坞对明星的抛弃和遗忘。',
        'viewing_guide': '### 最佳环境\n任何环境。注意开场——乔的尸体漂浮在泳池中，用画外音讲述自己的死亡。\n\n### 注意细节\n注意诺玛观看自己老电影的段落——葛洛丽亚·斯旺森本人就是默片巨星，她看的是自己的真实作品。',
        'platforms': [
            {'name': 'Paramount+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['彗星美人', '雨中曲'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'singin-in-the-rain': {
        'cn': '雨中曲', 'en': "Singin' in the Rain", 'year': '1952',
        'director': '斯坦利·多南 (Stanley Donen)', 'country': '美国',
        'genre': '喜剧 / 爱情 / 歌舞', 'runtime': '103分钟', 'douban': '8.9', 'imdb': '8.3',
        'synopsis': '1927年，好莱坞从默片时代转向有声片。明星唐·洛克伍德和搭档莱蒙·布朗特面临危机——莱蒙的声音不适合有声片。唐爱上了配音演员凯西，三人合作制作了一部歌舞片。',
        'theme_analysis': '好莱坞最欢乐的电影之一，也是关于电影本身的最佳电影。吉恩·凯利的"雨中曲"独舞是影史最快乐的场景——在雨中唱歌跳舞，象征着对生活和艺术的热爱。',
        'viewing_guide': '### 最佳环境\n任何时间。吉恩·凯利的舞蹈是影片的灵魂——他不是在表演，而是在飞翔。\n\n### 注意细节\n注意"雨中曲"场景的拍摄——凯利在拍摄时发烧到39度，但完成了这个完美的舞蹈。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['一个美国人在巴黎', '锦城春色'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-searchers': {
        'cn': '搜索者', 'en': 'The Searchers', 'year': '1956',
        'director': '约翰·福特 (John Ford)', 'country': '美国',
        'genre': '西部 / 冒险 / 剧情', 'runtime': '119分钟', 'douban': '7.8', 'imdb': '7.9',
        'synopsis': '内战老兵伊森·爱德华兹回到家乡，发现侄女黛比被科曼奇人掳走。他开始了长达五年的搜寻，但当他找到黛比时，却发现她已经融入科曼奇文化。伊森的种族主义让他陷入矛盾。',
        'theme_analysis': '约翰·福特最复杂的西部片。伊森·爱德华兹是影史最矛盾的"英雄"——他英勇、执着，但同时也是一个种族主义者。约翰·韦恩的表演让这个角色的内在冲突令人心碎。',
        'viewing_guide': '### 最佳环境\n注意 Monument Valley 的风景——福特用这片红色岩石创造了西部片的视觉神话。\n\n### 注意细节\n注意结尾——伊森最终没有进入家门，而是转身走向沙漠。他是永远的局外人。',
        'platforms': [
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['关山飞渡', '双虎屠龙'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'sunrise': {
        'cn': '日出', 'en': 'Sunrise: A Song of Two Humans', 'year': '1927',
        'director': 'F·W·茂瑙 (F.W. Murnau)', 'country': '美国',
        'genre': '剧情 / 爱情', 'runtime': '94分钟', 'douban': '8.9', 'imdb': '8.1',
        'synopsis': '乡村农夫被城市来的女人诱惑，计划谋杀自己的妻子。他带着妻子划船到湖中央，但在最后一刻无法下手。妻子逃跑到了城市，农夫追去请求原谅。两人在城市中重新发现了爱情。',
        'theme_analysis': '茂瑙从德国来到好莱坞的第一部作品，也是默片时代最后的辉煌。影片用表现主义的视觉风格和创新的移动摄影，讲述了一个关于救赎的爱情故事。',
        'viewing_guide': '### 最佳环境\n建议观看修复版，最好有现场配乐。注意茂瑙的摄影机运动——这在1927年是革命性的。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['诺斯费拉图', '最卑贱的人'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'battleship-potemkin': {
        'cn': '战舰波将金号', 'en': 'Battleship Potemkin', 'year': '1925',
        'director': '谢尔盖·爱森斯坦 (Sergei Eisenstein)', 'country': '苏联',
        'genre': '剧情 / 历史 / 战争', 'runtime': '75分钟', 'douban': '8.7', 'imdb': '7.9',
        'synopsis': '1905年，俄国战舰波将金号上的水兵因食物腐败而起义。影片最著名的段落是"敖德萨阶梯"——沙皇军队屠杀平民的场景，成为蒙太奇理论的经典教材。',
        'theme_analysis': '爱森斯坦用蒙太奇理论创造了革命性的电影语言。"敖德萨阶梯"——尽管历史上并未发生——却成为影史最具影响力的场景之一，展示了剪辑如何创造情感和意义。',
        'viewing_guide': '### 最佳环境\n建议观看修复版。注意"敖德萨阶梯"的剪辑节奏——爱森斯坦用147个镜头在7分钟内创造了混乱与恐怖。',
        'platforms': [
            {'name': 'YouTube', 'status': '🌐', 'note': '公共领域免费'},
        ],
        'related': ['十月', '罢工'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'metropolis': {
        'cn': '大都会', 'en': 'Metropolis', 'year': '1927',
        'director': '弗里茨·朗 (Fritz Lang)', 'country': '德国',
        'genre': '剧情 / 科幻', 'runtime': '153分钟', 'douban': '9.1', 'imdb': '8.3',
        'synopsis': '未来的城市中，上层阶级生活在地面上的天堂，而工人在地下劳作。统治者的儿子弗雷德发现了这个不公的世界，爱上了工人玛丽亚。科学家罗特旺制造了机器人玛丽亚，试图煽动工人暴动。',
        'theme_analysis': '德国表现主义和科幻电影的里程碑。弗里茨·朗用巨大的布景和灯光效果，创造了一个关于阶级分化和人性异化的视觉寓言。影片中的机器人形象影响了后世的无数科幻作品。',
        'viewing_guide': '### 最佳环境\n建议观看2010年的修复版（增加了25分钟遗失片段）。注意巨大的布景——这是影史最昂贵的默片。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['M就是凶手', '玩家马布斯博士'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-general': {
        'cn': '将军号', 'en': 'The General', 'year': '1926',
        'director': '巴斯特·基顿 (Buster Keaton)', 'country': '美国',
        'genre': '喜剧 / 动作 / 战争', 'runtime': '67分钟', 'douban': '8.9', 'imdb': '8.1',
        'synopsis': '内战时期，火车司机约翰尼·格雷被南方军队拒绝入伍，因为他的工作更重要。当北方间谍偷走了他的火车"将军号"和女友安时，约翰尼独自驾驶另一辆火车展开追逐。',
        'theme_analysis': '巴斯特·基顿最伟大的作品。他用实景拍摄和真实的火车，创造了影史最精彩的追逐场面。基顿面无表情的表演——"伟大的石头脸"——让他的喜剧更加纯粹。',
        'viewing_guide': '### 最佳环境\n任何环境。注意所有的特技都是基顿亲自完成——没有替身，没有特效。',
        'platforms': [
            {'name': 'YouTube', 'status': '🌐', 'note': '公共领域免费'},
        ],
        'related': ['航海家', ' Sherlock Jr. '],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-passion-of-joan-of-arc': {
        'cn': '圣女贞德的受难', 'en': 'The Passion of Joan of Arc', 'year': '1928',
        'director': '卡尔·西奥多·德莱叶 (Carl Theodor Dreyer)', 'country': '法国',
        'genre': '剧情 / 传记 / 历史', 'runtime': '96分钟', 'douban': '8.7', 'imdb': '8.2',
        'synopsis': '1431年，贞德接受宗教法庭的审判。影片几乎完全由特写镜头组成，展现了她面对酷刑和死亡时的坚定信仰。',
        'theme_analysis': '德莱叶用极端的特写镜头创造了影史最震撼的表演。玛利亚·法奥康涅蒂饰演的贞德——据说她在拍摄期间真的经历了精神崩溃——让观众无法移开视线。',
        'viewing_guide': '### 最佳环境\n建议观看修复版。注意德莱叶的构图——几乎全是脸部特写，没有任何分散注意力的布景。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['吸血鬼', '诺言'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'man-with-a-movie-camera': {
        'cn': '持摄影机的人', 'en': 'Man with a Movie Camera', 'year': '1929',
        'director': '吉加·维尔托夫 (Dziga Vertov)', 'country': '苏联',
        'genre': '纪录片', 'runtime': '68分钟', 'douban': '9.1', 'imdb': '8.4',
        'synopsis': '维尔托夫用一天的时间展现了苏联城市的日常生活——起床、工作、娱乐、死亡。影片没有字幕、没有演员、没有剧本，只有纯粹的影像和蒙太奇。',
        'theme_analysis': '纪录片史上的革命性作品。维尔托夫提出了"电影眼睛"理论——摄影机比人眼更能捕捉真实。影片中的双重曝光、慢动作和停格动画，在今天看来依然前卫。',
        'viewing_guide': '### 最佳环境\n建议观看现代配乐版。注意维尔托夫的蒙太奇节奏——他用剪辑创造了音乐般的韵律。',
        'platforms': [
            {'name': 'YouTube', 'status': '🌐', 'note': '公共领域免费'},
        ],
        'related': ['战舰波将金号', '柏林，城市交响曲'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'un-chien-andalou': {
        'cn': '一条安达鲁狗', 'en': 'Un Chien Andalou', 'year': '1929',
        'director': '路易斯·布努埃尔 / 萨尔瓦多·达利', 'country': '法国',
        'genre': '短片 / 奇幻', 'runtime': '16分钟', 'douban': '8.2', 'imdb': '7.7',
        'synopsis': '一系列没有逻辑联系的意象：剃刀割开眼球、男人拖着钢琴（上面躺着两头死驴）、女人被车撞死又复活。影片拒绝任何叙事或解释。',
        'theme_analysis': '超现实主义电影的奠基之作。布努埃尔和达利用梦境的逻辑创造了这部影片——"不要任何可能产生理性解释的想法"。眼球被割开的场景是影史最令人震惊的画面之一。',
        'viewing_guide': '### 最佳环境\n仅16分钟，但冲击力极强。注意布努埃尔用Buñuel自己的手"割开"了眼球——他扮演的是割眼球的男人。',
        'platforms': [
            {'name': 'YouTube', 'status': '🌐', 'note': '公共领域免费'},
        ],
        'related': ['黄金时代', '资产阶级的审慎魅力'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'rome-open-city': {
        'cn': '罗马，不设防的城市', 'en': 'Rome, Open City', 'year': '1945',
        'director': '罗伯托·罗西里尼 (Roberto Rossellini)', 'country': '意大利',
        'genre': '剧情 / 战争', 'runtime': '103分钟', 'douban': '8.1', 'imdb': '8.0',
        'synopsis': '1944年的罗马，地下抵抗运动领袖乔治·曼弗雷迪被纳粹追捕。他寻求朋友弗朗西斯科和女友皮娜的帮助，但皮娜在街头被德军射杀。曼弗雷迪最终被捕并遭受酷刑。',
        'theme_analysis': '意大利新现实主义的开山之作。罗西里尼用非职业演员、实景拍摄和低预算，创造了一种前所未有的真实感。影片拍摄时罗马刚刚解放，废墟是真实的。',
        'viewing_guide': '### 最佳环境\n注意影片的真实感——街道、建筑和人物都是真实的罗马生活。安娜·马尼亚尼饰演的皮娜是影史最难忘的女性角色之一。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['偷自行车的人', '德意志零年'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'la-terra-trema': {
        'cn': '大地在波动', 'en': 'La Terra Trema', 'year': '1948',
        'director': '卢基诺·维斯康蒂 (Luchino Visconti)', 'country': '意大利',
        'genre': '剧情', 'runtime': '160分钟', 'douban': '8.2', 'imdb': '7.8',
        'synopsis': '西西里岛的一个渔村，渔民尼托尼决定绕过中间商直接出售鱼类，但遭到资本家的打压。他的家庭因此陷入困境，母亲和姐妹们被迫出卖劳力，哥哥加入黑社会。',
        'theme_analysis': '维斯康蒂用新现实主义的手法展现了阶级斗争。影片中的渔民都是非职业演员，讲的是当地方言。它是马克思主义电影理论的实践——艺术必须为政治服务。',
        'viewing_guide': '### 最佳环境\n需要耐心（160分钟）。注意维斯康蒂对渔村风景的描绘——大海既是生存的来源，也是压迫的象征。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['豹', '白夜'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'last-year-at-marienbad': {
        'cn': '去年在马里昂巴德', 'en': 'Last Year at Marienbad', 'year': '1961',
        'director': '阿兰·雷乃 (Alain Resnais)', 'country': '法国/意大利',
        'genre': '剧情 / 爱情 / 悬疑', 'runtime': '94分钟', 'douban': '8.3', 'imdb': '7.7',
        'synopsis': '在一个豪华的巴洛克酒店中，男人X告诉女人A他们去年曾在马里昂巴德相遇并约定今年私奔。但A不记得这一切。时间和记忆的边界在影片中彻底崩塌。',
        'theme_analysis': '雷乃用最纯粹的影像探讨了记忆与时间的本质。影片没有"真相"——有的只是关于过去的不同版本。它的叙事结构影响了后世的无数电影，从《穆赫兰道》到《记忆碎片》。',
        'viewing_guide': '### 最佳环境\n完全安静。放弃对"理解剧情"的期待——感受氛围比寻找答案更重要。\n\n### 注意细节\n注意影片中的摄影机运动——它像幽灵一样在酒店的走廊中滑行。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['广岛之恋', '穆里埃尔'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'cleo-from-5-to-7': {
        'cn': '五至七时的克莱奥', 'en': 'Cléo from 5 to 7', 'year': '1962',
        'director': '阿涅斯·瓦尔达 (Agnès Varda)', 'country': '法国/意大利',
        'genre': '剧情 / 喜剧 / 音乐', 'runtime': '90分钟', 'douban': '8.6', 'imdb': '7.9',
        'synopsis': '流行歌手克莱奥等待体检结果的两小时（下午五点到七点）。她在这90分钟内经历了从自恋到恐惧再到觉醒的转变，最终在公园里遇到了一位即将出征的士兵。',
        'theme_analysis': '瓦尔达用实时叙事和女性视角，展现了1960年代巴黎的一个切片。影片的前半部分是克莱奥作为"被观看的对象"，后半部分是她成为"观看的主体"——这是女性主义电影理论的经典文本。',
        'viewing_guide': '### 最佳环境\n在巴黎街头漫步后观看。注意瓦尔达对巴黎街头的捕捉——每一个场景都是真实的，路人都是真实的市民。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版'},
        ],
        'related': ['天涯沦落女', '幸福'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'the-adventure': {
        'cn': '奇遇', 'en': "L'Avventura", 'year': '1960',
        'director': '米开朗基罗·安东尼奥尼 (Michelangelo Antonioni)', 'country': '意大利/法国',
        'genre': '剧情 / 悬疑', 'runtime': '143分钟', 'douban': '8.4', 'imdb': '7.8',
        'synopsis': '安娜和男友桑德罗以及朋友克劳迪娅去地中海小岛度假。安娜突然失踪，桑德罗和克劳迪娅在寻找她的过程中逐渐产生了感情。但安娜的下落始终成谜。',
        'theme_analysis': '安东尼奥尼用"失踪"作为隐喻，探讨了现代性的空虚和人际关系的疏离。影片在戛纳首映时被观众嘘声，但最终获得了评审团奖，并彻底改变了电影语言。',
        'viewing_guide': '### 最佳环境\n需要耐心。安东尼奥尼的节奏缓慢，但每一个画面都是精心构图的。\n\n### 注意细节\n注意结尾——桑德罗在哭泣，克劳迪娅抚摸他的头。没有答案，只有安慰。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['夜', '蚀'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'harakiri': {
        'cn': '切腹', 'en': 'Harakiri', 'year': '1962',
        'director': '小林正树 (Masaki Kobayashi)', 'country': '日本',
        'genre': '剧情 / 动作 / 历史', 'runtime': '133分钟', 'douban': '9.4', 'imdb': '8.6',
        'synopsis': '1630年，没落武士津云半四郎来到诸侯宅邸请求切腹自杀。但他讲述了一个令人心碎的故事——他的女婿为了养活家人，用竹刀冒充真刀去"请求"切腹，却被逼迫真的切腹。津云来此是为了复仇。',
        'theme_analysis': '小林正树用完美的叙事结构（框架故事中的框架故事）解构了武士道的虚伪。影片是对日本封建制度的控诉——荣誉的名义下是残酷和冷漠。',
        'viewing_guide': '### 最佳环境\n安静、不受打扰。注意仲代达矢的表演——他从冷静到愤怒再到绝望的转变令人心碎。\n\n### 注意细节\n注意叙事结构——故事在讲述者和听众之间来回切换，每一次揭示都加深了悲剧。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['七武士', '人间的条件'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
    'ukiyo-e': {
        'cn': '雨月物语', 'en': 'Ugetsu', 'year': '1953',
        'director': '沟口健二 (Kenji Mizoguchi)', 'country': '日本',
        'genre': '剧情 / 奇幻 / 战争', 'runtime': '96分钟', 'douban': '8.6', 'imdb': '8.2',
        'synopsis': '战国时代，陶瓷工匠源十郎为了追求财富和幻境中的美女，抛弃了妻子宫木。当他从幻境中醒来，发现宫木已经死于战乱。他的邻居藤兵卫则为了成为武士而抛弃了妻子阿滨。',
        'theme_analysis': '沟口健二用一镜到底的长镜头和东方美学，讲述了一个关于欲望和幻灭的寓言。影片中的"幽灵"场景——源十郎在豪宅中享乐——是影史最超现实的段落之一。',
        'viewing_guide': '### 最佳环境\n注意沟口的长镜头——摄影机像水流一样在场景中移动，从不打断演员的表演。\n\n### 注意细节\n注意宫木的幽灵——她继续为源十郎做饭、照顾孩子，直到黎明发现自己是鬼魂。',
        'platforms': [
            {'name': 'Criterion Channel', 'status': '🌐', 'note': '正版修复版'},
        ],
        'related': ['西鹤一代女', '近松物语'],
        'sources': ['11-appendix/02-推荐影片.md'],
    },
}

# Helper function to generate slug
def make_slug(title):
    # Try English title first if available
    # For Chinese titles, use pinyin-like or just transliterate
    slug = title.lower().replace(' ', '-').replace(':', '').replace(',', '').replace('.', '').replace("'", '').replace('，', '-').replace('：', '-')
    slug = re.sub(r'[^a-z0-9\-]', '', slug)
    if not slug:
        import hashlib
        h = hashlib.md5(title.encode('utf-8')).hexdigest()[:8]
        return f"film-{h}"
    return slug[:60]

# Generate missing cards
print("Generating missing film cards...")
generated = 0
skipped = 0

for title in master:
    if title in cn_to_slug:
        skipped += 1
        continue
    
    # Try to find data
    slug = None
    data = None
    for s, d in FILM_DATA.items():
        if d.get('cn') == title or d.get('en') == title:
            slug = s
            data = d
            break
    
    if not data:
        # Generate minimal card
        slug = make_slug(title)
        data = {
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
            'slug': slug,
        }
    
    data['slug'] = slug or make_slug(title)
    gfc.save_card(data)
    generated += 1

print(f"\nDone! Generated: {generated}, Skipped (existing): {skipped}")
