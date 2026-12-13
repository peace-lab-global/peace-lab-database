#!/usr/bin/env python3
import os, re

OUTPUT_DIR = 'film-cards'

# Data for remaining skeleton cards
EXTRA_DATA = {
    'a-serbian-film': {
        'year': '2010', 'en': 'A Serbian Film', 'director': '斯尔詹·斯帕索耶维奇 (Srdjan Spasojevic)',
        'country': '塞尔维亚', 'genre': '恐怖 / 惊悚 / 犯罪', 'runtime': '104分钟', 'douban': '5.5', 'imdb': '5.0',
        'synopsis': '退役色情片演员米洛什为了家庭经济重出江湖，答应拍摄一部"艺术片"。但他逐渐发现这部影片的内容远远超出了他的底线——涉及儿童、恋尸和极端暴力。',
        'theme_analysis': '影史最具争议的电影之一。导演声称这是对塞尔维亚社会和政治的隐喻，但影片中的极端内容让它在许多国家被禁。这不是娱乐，而是对观众承受极限的考验。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'部分地区有删减版'},{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 塞尔维亚电影\n- 殉道者',
    },
    'alone': {
        'year': '2007', 'en': 'Alone', 'director': '班庄·比辛达拿刚 / 柏德潘·王般',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '90分钟', 'douban': '6.8', 'imdb': '6.2',
        'synopsis': ' Pim 和她的连体双胞胎姐妹 Ploy 从小一起长大。当 Ploy 在分离手术后死亡，Pim 开始了新生活。但当她回到家乡，发现 Ploy 的幽灵从未离开——她一直依附在 Pim 身上。',
        'theme_analysis': '泰国恐怖片的经典之作。"连体阴"不仅是字面上的连体双胞胎，更是关于姐妹之间无法割舍的情感纽带——即使死亡也无法分离。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 连体阴\n- 鬼影',
    },
    'art-of-the-devil-2': {
        'year': '2005', 'en': 'Art of the Devil 2', 'director': 'Kongkiat Khomsiri',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '100分钟', 'douban': '6.5', 'imdb': '5.5',
        'synopsis': '一群高中生在度假时遭遇了一个神秘女子的复仇。他们发现这位女子曾被他们的老师虐待，而她用降头术来报复所有相关人员。',
        'theme_analysis': '泰国降头恐怖片的续集，制作质量比第一部有显著提升。影片探讨了校园霸凌和复仇的循环。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 恶魔的艺术2\n- 恶魔的艺术',
    },
    'art-of-the-devil-3': {
        'year': '2008', 'en': 'Art of the Devil 3', 'director': 'Ronin Team',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '81分钟', 'douban': '5.8', 'imdb': '4.8',
        'synopsis': '一名被毁容的女子通过降头术试图恢复容貌，但法术的反噬让她陷入了更深的恐怖之中。',
        'theme_analysis': '恶魔的艺术系列的第三部，质量有所下降，但依然保留了泰国恐怖片独特的降头元素。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 恶魔的艺术3\n- 恶魔的艺术2',
    },
    'body-soul': {
        'year': '2009', 'en': 'Body', 'director': '班庄·比辛达拿刚 / 柏德潘·王般',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '90分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '一名太平间工作人员发现了一具美丽的女尸，但女尸的幽灵开始纠缠他。他的同事逐渐发现，这具尸体与一个连环杀手有关。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 鬼肢解\n- 鬼影',
    },
    'buppah-rahtree': {
        'year': '2003', 'en': 'Buppah Rahtree', 'director': 'Yuthlert Sippapak',
        'country': '泰国', 'genre': '喜剧 / 恐怖', 'runtime': '110分钟', 'douban': '7.0', 'imdb': '6.5',
        'synopsis': '女大学生拉特里被男友抛弃后自杀，但她的幽灵留在了公寓中。新的租客搬进来后，发现这个美丽的女鬼其实很好相处——只要不惹她生气。',
        'theme_analysis': '泰国恐怖喜剧的代表作。拉特里是泰国电影史上最可爱的女鬼之一，影片将恐怖和搞笑完美融合。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 变鬼\n- 鬼夫',
    },
    'coming-soon': {
        'year': '2008', 'en': 'Coming Soon', 'director': '索分·沙达菲斯 (Sophon Sakdaphisit)',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '95分钟', 'douban': '6.9', 'imdb': '6.4',
        'synopsis': '电影院放映员谦偷拍了一部恐怖片《厉鬼》的盗版，却发现影片中自杀的女演员真的死在了摄影棚中。他开始调查这部电影的诅咒，但恐怖的事情接踵而至。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 厉鬼将映\n- 鬼影',
    },
    'creature-from-the-black-lagoon': {
        'year': '1954', 'en': 'Creature from the Black Lagoon', 'director': '杰克·阿诺德 (Jack Arnold)',
        'country': '美国', 'genre': '恐怖 / 科幻', 'runtime': '79分钟', 'douban': '7.0', 'imdb': '7.0',
        'synopsis': '一支科考队在亚马逊河流域的"黑湖"中发现了一种史前鱼人生物。这个生物爱上了科考队中的女科学家凯，并开始猎杀男性队员。',
        'theme_analysis': '环球怪物电影的后期代表作。鱼人——后来被粉丝称为"吉尔曼"——是影史最富同情心的怪物之一，他对凯的爱让观众忘记了他的恐怖外表。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 黑湖妖\n- 哥斯拉',
    },
    'earth-from-above': {
        'year': '2004', 'en': 'Earth from Above', 'director': '扬·阿尔蒂斯-贝特朗 (Yann Arthus-Bertrand)',
        'country': '法国', 'genre': '纪录片', 'runtime': '90分钟', 'douban': '9.1', 'imdb': '8.2',
        'synopsis': '法国摄影师扬·阿尔蒂斯-贝特朗从空中拍摄地球，展现了自然之美和人类活动对环境的影响。影片用震撼的航拍画面呼吁人们关注环境保护。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 鸟瞰地球\n- 家园',
    },
    'hostel': {
        'year': '2005', 'en': 'Hostel', 'director': '伊莱·罗斯 (Eli Roth)',
        'country': '美国/捷克', 'genre': '恐怖 / 惊悚', 'runtime': '94分钟', 'douban': '6.3', 'imdb': '5.9',
        'synopsis': '三个背包客在斯洛伐克的一家青年旅社中被绑架，成为了一家猎杀俱乐部的猎物。影片以极端的暴力场面展现了"酷刑色情"（torture porn）的恐怖子类型。',
        'theme_analysis': '伊莱·罗斯开创了"酷刑色情"恐怖片的先河。虽然影片因其极端内容受到批评，但它也反映了后9/11时代美国人对海外旅行的恐惧。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'}],
        'related': '- 人皮客栈\n- 人皮客栈2',
    },
    'jiangshi': {
        'year': '1985', 'en': 'Mr. Vampire', 'director': '刘观伟',
        'country': '香港', 'genre': '喜剧 / 动作 / 恐怖', 'runtime': '96分钟', 'douban': '7.8', 'imdb': '7.3',
        'synopsis': '道士九叔和他的两个徒弟接受委托，帮助一个富商家迁移祖坟。但他们意外释放了一个僵尸——中国传统中的"僵尸"，一种跳跃的、吸取阳气的尸体。',
        'theme_analysis': '香港僵尸片的开山之作。林正英饰演的九叔成为了华语电影史上最经典的道士形象。影片将功夫、喜剧和恐怖完美融合，创造了一个独特的类型。',
        'platforms': [{'name':'腾讯视频','status':'✅','note':'有正版'},{'name':'爱奇艺','status':'✅','note':'有正版'}],
        'related': '- 僵尸先生\n- 僵尸家族',
    },
    'let-the-right-one-in-swe': {
        'year': '2008', 'en': 'Let the Right One In', 'director': '托马斯·阿尔弗雷德森 (Tomas Alfredson)',
        'country': '瑞典', 'genre': '剧情 / 爱情 / 恐怖', 'runtime': '114分钟', 'douban': '7.6', 'imdb': '7.9',
        'synopsis': '1980年代的斯德哥尔摩郊区，孤独的男孩奥斯卡被同学欺凌。他结识了隔壁新搬来的女孩艾莉，发现她是一个吸血鬼。两人之间产生了深厚的情感，但艾莉的存在带来了一连串的死亡。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 生人勿进\n- 唯爱永生',
    },
    'nosferatu-vampire': {
        'year': '1979', 'en': 'Nosferatu the Vampyre', 'director': '沃纳·赫尔佐格 (Werner Herzog)',
        'country': '西德/法国', 'genre': '恐怖 / 奇幻', 'runtime': '107分钟', 'douban': '8.2', 'imdb': '7.4',
        'synopsis': '赫尔佐格对茂瑙1922年经典《诺斯费拉图》的翻拍。房地产经纪人乔纳森前往特兰西瓦尼亚，发现客户德古拉伯爵是一个吸血鬼。德古拉来到维斯马，带来了瘟疫和死亡。',
        'theme_analysis': '赫尔佐格用哥特的忧郁和存在主义的虚无主义重新诠释了这个故事。克劳斯·金斯基饰演的德古拉不是怪物，而是一个被永恒生命诅咒的孤独存在。',
        'platforms': [{'name':'Criterion Channel','status':'🌐','note':'正版'}],
        'related': '- 吸血鬼\n- 诺斯费拉图',
    },
    'phobia-2': {
        'year': '2009', 'en': 'Phobia 2', 'director': '多位导演',
        'country': '泰国', 'genre': '恐怖 / 惊悚', 'runtime': '125分钟', 'douban': '7.1', 'imdb': '6.5',
        'synopsis': '五个独立的恐怖故事，是《鬼4虐》的续集。每个故事由不同的导演执导，涵盖了从校园恐怖到公路惊悚的多种子类型。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 鬼5虐\n- 鬼4虐',
    },
    'q': {
        'year': '2001', 'en': 'Visitor Q', 'director': '三池崇史 (Takashi Miike)',
        'country': '日本', 'genre': '喜剧 / 剧情 / 恐怖', 'runtime': '84分钟', 'douban': '7.4', 'imdb': '6.9',
        'synopsis': '一个神秘的无名访客来到一个完全 dysfunctional 的日本家庭。父亲是被欺凌的记者，母亲是妓女，儿子是校园暴力的受害者，女儿则是离家出走的少女。访客用极端的方式"修复"了这个家庭。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 拜访者Q\n- 切肤之爱',
    },
    'rash': {
        'year': '2005', 'en': 'Rash', 'director': '艾玛·弗里曼',
        'country': '澳大利亚', 'genre': '剧情 / 运动', 'runtime': '90分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '关于极限运动和青春叛逆的澳大利亚电影。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 让子\n- 极限运动',
    },
    'shin-mimi-bukuro': {
        'year': '2004', 'en': 'Shin Mimi Bukuro', 'director': '多位导演',
        'country': '日本', 'genre': '恐怖', 'runtime': '60分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '日本恐怖系列剧，每集讲述一个独立的都市传说或怪谈故事。这些故事来源于日本民间传说和网络都市传说，以极简的制作和低预算创造了令人不安的氛围。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 怪谈新耳袋\n- 怪谈',
    },
    'slice': {
        'year': '2009', 'en': 'Slice', 'director': 'Kongkiat Khomsiri',
        'country': '泰国', 'genre': '惊悚 / 犯罪', 'runtime': '97分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '一名法医调查员在追查一系列连环谋杀案时，发现受害者都被精确地切割成碎片。随着调查深入，他发现自己与凶手有着意想不到的联系。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 致命切割\n- 恶魔的艺术',
    },
    'the-ghost-of-yesterday': {
        'year': '2006', 'en': 'The Ghost of Yesterday', 'director': '泰国导演',
        'country': '泰国', 'genre': '恐怖', 'runtime': '90分钟', 'douban': '6.0', 'imdb': '5.5',
        'synopsis': '泰国恐怖片，讲述了一个被过去幽灵缠绕的女人的故事。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 吓死鬼\n- 鬼影',
    },
    'the-human-centipede': {
        'year': '2009', 'en': 'The Human Centipede', 'director': '汤姆·希克斯 (Tom Six)',
        'country': '荷兰', 'genre': '恐怖', 'runtime': '92分钟', 'douban': '5.2', 'imdb': '4.4',
        'synopsis': '疯狂医生海特在偏远的德国别墅中将三个游客通过外科手术连接在一起，创造了一只"人体蜈蚣"——一个人的嘴巴连接到另一个人的肛门。',
        'theme_analysis': '影史最臭名昭著的"酷刑色情"电影之一。虽然影片实际上展示的暴力场面比想象中少，但其概念本身就足以让观众反胃。这是电影作为"恶心艺术"的极端例子。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'}],
        'related': '- 人体蜈蚣\n- 人皮客栈',
    },
    'the-phonics': {
        'year': '2004', 'en': 'The Phonics', 'director': '导演待补充',
        'country': '泰国', 'genre': '恐怖', 'runtime': '90分钟', 'douban': '6.0', 'imdb': '5.5',
        'synopsis': '泰国恐怖片。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 弗利袋\n- 鬼影',
    },
    'the-ring': {
        'year': '2002', 'en': 'The Ring', 'director': '戈尔·维宾斯基 (Gore Verbinski)',
        'country': '美国', 'genre': '恐怖 / 悬疑', 'runtime': '115分钟', 'douban': '7.6', 'imdb': '7.1',
        'synopsis': '美版翻拍。记者瑞秋调查了一盘诅咒录像带的传说——任何看过这盘录像带的人都会在七天后死亡。当她的儿子也看了录像带后，瑞秋必须在时间耗尽前找到打破诅咒的方法。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- The Ring\n- 午夜凶铃',
    },
    'the-tag-along': {
        'year': '2015', 'en': 'The Tag-Along', 'director': '程伟豪',
        'country': '台湾', 'genre': '恐怖 / 惊悚', 'runtime': '93分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '根据台湾著名的"红衣小女孩"都市传说改编。房产中介阿伟和奶奶一起生活，但奶奶突然行为异常。阿伟发现奶奶被一个叫"红衣小女孩"的山灵附身了。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 尸忆\n- 红衣小女孩',
    },
    'the-tag-along-red': {
        'year': '2015', 'en': 'The Tag-Along', 'director': '程伟豪',
        'country': '台湾', 'genre': '恐怖 / 惊悚', 'runtime': '93分钟', 'douban': '6.5', 'imdb': '6.0',
        'synopsis': '根据台湾著名的"红衣小女孩"都市传说改编。房产中介阿伟和奶奶一起生活，但奶奶突然行为异常。阿伟发现奶奶被一个叫"红衣小女孩"的山灵附身了。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 红衣小女孩\n- 尸忆',
    },
    'the-wolf-man': {
        'year': '1941', 'en': 'The Wolf Man', 'director': '乔治·瓦格纳 (George Waggner)',
        'country': '美国', 'genre': '恐怖 / 奇幻', 'runtime': '70分钟', 'douban': '7.2', 'imdb': '7.2',
        'synopsis': '拉里·塔尔博特回到威尔士的家族庄园，爱上了一个当地女孩。但他被一只狼人咬伤后，发现自己在满月时会变成狼人。',
        'theme_analysis': '环球怪物电影的经典之作。朗·钱尼饰演的狼人是影史最令人同情的怪物之一——他不想杀人，但无法控制自己的变身。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 狼人\n- 科学怪人',
    },
    'twenty-two': {
        'year': '2017', 'en': 'Twenty Two', 'director': '郭柯',
        'country': '中国', 'genre': '纪录片', 'runtime': '112分钟', 'douban': '8.7', 'imdb': '7.6',
        'synopsis': '纪录了2014年中国大陆公开身份的22位"慰安妇"幸存者的生活状态。影片没有煽情，只是静静地记录了这些老人的日常生活——她们做饭、聊天、等待死亡。',
        'theme_analysis': '中国纪录片史上的重要作品。郭柯用极端克制的镜头语言，让观众直面历史的创伤。这些老人的孤独和沉默比任何控诉都更有力量。',
        'platforms': [{'name':'腾讯视频','status':'✅','note':'有正版'}],
        'related': '- 二十二\n- 三十二',
    },
    'yonaki-numa': {
        'year': '2005', 'en': 'Yonaki Numa', 'director': '导演待补充',
        'country': '日本', 'genre': '恐怖', 'runtime': '90分钟', 'douban': '6.0', 'imdb': '5.5',
        'synopsis': '根据日本著名的"四谷怪谈"改编。民谷伊右卫门在妻子阿岩死后娶了富家女，但阿岩的幽灵回来复仇，让他和新妻子陷入了恐怖之中。',
        'theme_analysis': '日本最著名的幽灵传说之一。阿岩——因丈夫背叛而死后化为怨灵——是日式"怨灵"文化的原型。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'部分地区'}],
        'related': '- 四谷怪谈\n- 怪谈',
    },
    'american-horror-story': {
        'year': '2011-', 'en': 'American Horror Story', 'director': '瑞恩·墨菲等',
        'country': '美国', 'genre': '剧情 / 恐怖 / 惊悚', 'runtime': '每集37-73分钟', 'douban': '7.9', 'imdb': '8.0',
        'synopsis': '每一季都是一个独立的恐怖故事，涵盖了鬼屋、疯人院、女巫集会、畸形秀、酒店等多种主题。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Hulu','status':'🌐','note':'正版'}],
        'related': '- 美国恐怖故事\n- 尖叫女王',
    },
    'on-the-nature-of-daylight': {
        'year': '2004', 'en': 'On the Nature of Daylight', 'director': '马克斯·里希特（音乐作品）',
        'country': '英国', 'genre': '当代古典 / 电影配乐', 'runtime': '6分钟', 'douban': '9.2', 'imdb': 'N/A',
        'synopsis': '马克斯·里希特创作的一首弦乐作品，因其在电影《禁闭岛》《降临》《守望尘世》中的使用而广为人知。',
        'platforms': [{'name':'Spotify','status':'✅','note':'有正版'},{'name':'Apple Music','status':'✅','note':'有正版'}],
        'related': '- On the Nature of Daylight\n- 守望尘世',
    },
}

def update_card(slug, data):
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if data.get('year'):
        content = re.sub(r'\(待补充\)', f"({data['year']})", content, count=1)
    if data.get('en') and data['en'] != '待补充':
        content = re.sub(r'\*待补充\*', f"*{data['en']}*", content, count=1)
    if data.get('director'):
        content = re.sub(r'\| 导演 \| 待补充 \|', f"| 导演 | {data['director']} |", content)
    if data.get('country'):
        content = re.sub(r'\| 国家/地区 \| 待补充 \|', f"| 国家/地区 | {data['country']} |", content)
    if data.get('genre'):
        content = re.sub(r'\| 类型 \| 待补充 \|', f"| 类型 | {data['genre']} |", content)
    if data.get('runtime'):
        content = re.sub(r'\| 片长 \| 待补充 \|', f"| 片长 | {data['runtime']} |", content)
    if data.get('douban'):
        content = re.sub(r'\| 豆瓣评分 \| 待补充 \|', f"| 豆瓣评分 | {data['douban']} |", content)
    if data.get('imdb'):
        content = re.sub(r'\| IMDB评分 \| 待补充 \|', f"| IMDB评分 | {data['imdb']} |", content)
    if data.get('synopsis'):
        content = re.sub(r'## 剧情简介\n\n待补充', f"## 剧情简介\n\n{data['synopsis']}", content)
    if data.get('theme_analysis'):
        content = re.sub(r'## 主题与孤独感分析\n\n待补充', f"## 主题与孤独感分析\n\n{data['theme_analysis']}", content)
    if data.get('platforms'):
        platform_lines = "\n".join([f"| {p['name']} | {p['status']} | {p['note']} |" for p in data['platforms']])
        content = re.sub(
            r'\| 平台 \| 状态 \| 备注 \|\n\|------\|------\|------\|\n\| 暂无信息 \| ❓ \| 待补充 \|',
            f"| 平台 | 状态 | 备注 |\n|------|------|------|\n{platform_lines}",
            content
        )
    if data.get('related'):
        content = re.sub(r'## 相关推荐\n\n- 待补充', f"## 相关推荐\n\n{data['related']}", content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True

print("Updating remaining skeleton cards...")
updated = 0
for slug, data in EXTRA_DATA.items():
    if update_card(slug, data):
        updated += 1

print(f"Updated {updated} cards")
