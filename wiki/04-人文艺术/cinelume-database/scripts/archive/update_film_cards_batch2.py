#!/usr/bin/env python3
"""Batch update film cards - Batch 2 (Horror & Classics)."""

import os
import re

OUTPUT_DIR = 'film-cards'

FILM_DB = {
    'halloween': {
        'cn': '万圣节', 'en': 'Halloween', 'year': '1978',
        'director': '约翰·卡朋特 (John Carpenter)', 'country': '美国',
        'genre': '恐怖 / 惊悚', 'runtime': '91分钟', 'douban': '7.1', 'imdb': '7.7',
        'synopsis': '迈克尔·迈尔斯在万圣节之夜从精神病院逃脱，回到故乡哈顿菲尔德，开始了一场无差别的屠杀。 babysitter 劳瑞成为他的主要目标。',
        'theme_analysis': ' slasher 类型片的开山之作。迈克尔·迈尔斯是"不可阻挡的邪恶"的化身——他没有动机、没有情感、无法被杀死。这种无动机恐怖正是最纯粹的恐惧。',
        'viewing_guide': '### 最佳环境\n深夜、独自一人。注意约翰·卡朋特自己创作的合成器配乐——简单却令人不寒而栗。\n\n### 心理准备\n以今天的标准看，血腥场面很克制，但紧张氛围依然是顶级的。\n\n### 注意细节\n注意迈克尔第一次摘下面具的时刻——那是一张普通得令人不安的脸。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Shudder', 'status': '🌐', 'note': '恐怖片专门平台'},
        ],
    },
    'nightmare-on-elm-street': {
        'cn': '猛鬼街', 'en': 'A Nightmare on Elm Street', 'year': '1984',
        'director': '韦斯·克雷文 (Wes Craven)', 'country': '美国',
        'genre': '恐怖 / 奇幻', 'runtime': '91分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '榆树街的青少年们在梦中被一个烧伤脸的怪人弗莱迪·克鲁格追杀。如果在梦中死去，现实中也会死亡。',
        'theme_analysis': '弗莱迪是1980年代恐怖片的标志性反派。他将梦境——人类最私密、最脆弱的空间——变成了杀戮场。影片探讨了创伤如何在代际间传递。',
        'viewing_guide': '### 最佳环境\n睡前观看效果最佳（或者最差）。看完你可能不敢睡觉。\n\n### 心理准备\n第一部是最纯粹的恐怖，续集逐渐走向喜剧化。建议只看前3部。\n\n### 注意细节\n注意弗莱迪手套的制作过程——那是影史最经典的恐怖道具之一。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'friday-13th': {
        'cn': '十三号星期五', 'en': 'Friday the 13th', 'year': '1980',
        'director': '肖恩·S·坎宁安 (Sean S. Cunningham)', 'country': '美国',
        'genre': '恐怖 / 惊悚', 'runtime': '95分钟', 'douban': '6.3', 'imdb': '6.4',
        'synopsis': '水晶湖夏令营重新开放，但一个神秘的杀手开始逐一杀害营地辅导员。传说中的"十三号星期五"诅咒似乎成真了。',
        'theme_analysis': '砍杀片（slasher）类型的经典模板：年轻男女、偏僻营地、性惩罚、面具杀手。杰森的面具已成为流行文化的标志性符号。',
        'viewing_guide': '### 最佳环境\n适合与朋友一起观看，边吐槽边笑。\n\n### 心理准备\n不要期待艺术性，这是一部纯粹的商业恐怖片。它的历史意义大于艺术价值。\n\n### 注意细节\n注意第一部的杀手身份——不是杰森，而是他的母亲。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
        ],
    },
    'scream': {
        'cn': '惊声尖叫', 'en': 'Scream', 'year': '1996',
        'director': '韦斯·克雷文 (Wes Craven)', 'country': '美国',
        'genre': '恐怖 / 悬疑 / 喜剧', 'runtime': '111分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '小镇上出现了一个模仿恐怖电影情节的连环杀手"鬼脸"。女主角西德尼在好友和记者的帮助下，试图揭开杀手的真面目。',
        'theme_analysis': '《惊声尖叫》是元恐怖片的里程碑。它让角色们意识到自己是"恐怖电影中的角色"，这种自我指涉彻底颠覆了类型片的规则。',
        'viewing_guide': '### 最佳环境\n适合恐怖片爱好者观看，因为片中充满了对其他经典恐怖片的致敬和调侃。\n\n### 心理准备\n既有 Jump Scare 又有黑色幽默，是一部"聪明的恐怖片"。\n\n### 注意细节\n注意角色们讨论"恐怖片生存法则"的场景——它们既是讽刺也是真正的提示。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
            {'name': 'Paramount+', 'status': '🌐', 'note': '正版'},
        ],
    },
    'texas-chain-saw-massacre': {
        'cn': '德州电锯杀人狂', 'en': 'The Texas Chain Saw Massacre', 'year': '1974',
        'director': '托比·霍珀 (Tobe Hooper)', 'country': '美国',
        'genre': '恐怖', 'runtime': '83分钟', 'douban': '7.2', 'imdb': '7.4',
        'synopsis': '五个年轻人去德州乡村探望祖坟，却误入一个食人家族的地盘。电锯狂人"皮脸"开始追杀他们。',
        'theme_analysis': '低成本独立恐怖片的开山之作。影片几乎不使用血腥镜头，却通过快速剪辑、刺耳音效和疯狂的表演创造了令人窒息的恐惧。',
        'viewing_guide': '### 最佳环境\n在嘈杂环境中观看可能更好，因为音效设计极为刺耳。\n\n### 心理准备\n影片极其粗糙、原始，这种"脏"感正是其魅力所在。\n\n### 注意细节\n注意皮脸面具——那是用真实的人类皮肤制作的（道具）。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
            {'name': 'Tubi', 'status': '🌐', 'note': '免费观看'},
        ],
    },
    'night-of-living-dead': {
        'cn': '活死人之夜', 'en': 'Night of the Living Dead', 'year': '1968',
        'director': '乔治·A·罗梅罗 (George A. Romero)', 'country': '美国',
        'genre': '恐怖', 'runtime': '96分钟', 'douban': '7.3', 'imdb': '7.9',
        'synopsis': '一群陌生人被困在宾夕法尼亚州的一座农舍中，外面被复活的死人包围。他们必须合作求生，但内部的猜忌比外部的丧尸更致命。',
        'theme_analysis': '现代丧尸片的鼻祖。罗梅罗不仅创造了丧尸类型，更以黑人主角和悲观的结局，对1960年代的美国社会进行了尖锐的批判。',
        'viewing_guide': '### 最佳环境\n由于是黑白片，建议在较暗的环境中观看。\n\n### 心理准备\n节奏较慢，但结局是影史上最令人震惊的之一。\n\n### 注意细节\n注意主角本（Ben）的种族身份——这在1968年是好莱坞罕见的设定。',
        'platforms': [
            {'name': 'Bilibili', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'YouTube', 'status': '🌐', 'note': '免费正版（公共领域）'},
            {'name': 'Tubi', 'status': '🌐', 'note': '免费观看'},
        ],
    },
    'rosemarys-baby': {
        'cn': '罗斯玛丽的婴儿', 'en': 'Rosemary\'s Baby', 'year': '1968',
        'director': '罗曼·波兰斯基 (Roman Polanski)', 'country': '美国',
        'genre': '恐怖 / 剧情', 'runtime': '137分钟', 'douban': '8.2', 'imdb': '8.0',
        'synopsis': '年轻妻子罗斯玛丽搬到新公寓后怀孕，但她开始怀疑邻居们是一个邪教组织，想要夺走她的孩子。',
        'theme_analysis': '心理恐怖的巅峰之作。影片的恐怖不是来自怪物，而是来自女主角的信任被最亲近的人背叛。波兰斯基将日常空间变成了恐惧的来源。',
        'viewing_guide': '### 最佳环境\n建议在白天观看，因为心理压迫感极强。\n\n### 心理准备\n影片极其缓慢，但最后一幕会让所有等待都值得。\n\n### 注意细节\n注意米亚·法罗的短发造型——那是她为了角色真的剪掉的。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Paramount+', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'suspiria': {
        'cn': '阴风阵阵', 'en': 'Suspiria', 'year': '1977',
        'director': '达里奥·阿基多 (Dario Argento)', 'country': '意大利',
        'genre': '恐怖', 'runtime': '98分钟', 'douban': '7.5', 'imdb': '7.3',
        'synopsis': '美国芭蕾舞学生苏西来到德国弗莱堡的一所精英舞蹈学院，却发现学校背后隐藏着女巫崇拜的黑暗秘密。',
        'theme_analysis': '铅黄电影（Giallo）的巅峰之作。阿基多用极致的色彩（血红、钴蓝、翡翠绿）和哥布林乐队的配乐，创造了一个超现实的噩梦世界。',
        'viewing_guide': '### 最佳环境\n务必在画质最好的设备上观看，因为色彩是本片的核心。\n\n### 心理准备\n剧情逻辑性不强，但视听体验是顶级的。把它当作一场噩梦来看。\n\n### 注意细节\n注意建筑内部的设计——所有的门、窗户和走廊都具有压迫性的几何美感。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Shudder', 'status': '🌐', 'note': '正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'fly': {
        'cn': '变蝇人', 'en': 'The Fly', 'year': '1986',
        'director': '大卫·柯南伯格 (David Cronenberg)', 'country': '美国/加拿大',
        'genre': '科幻 / 恐怖 / 爱情', 'runtime': '96分钟', 'douban': '7.4', 'imdb': '7.6',
        'synopsis': '科学家塞斯·布朗多在实验传送装置时，一只苍蝇意外进入传送舱。他的基因与苍蝇融合，开始逐步变成一只人蝇混合怪物。',
        'theme_analysis': '身体恐怖（Body Horror）的代表作。柯南伯格将爱情的毁灭与身体的变异结合，探讨了疾病、衰老与身份认同的深层恐惧。',
        'viewing_guide': '### 最佳环境\n不要在吃饭时观看。本片包含大量令人不适的身体变异场面。\n\n### 心理准备\n这是杰夫·高布伦最出色的表演。他的转变令人心碎。\n\n### 注意细节\n注意化妆特效——没有使用CGI，全部是实景特效，这也是影片最令人震撼的地方。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Disney+', 'status': '🌐', 'note': '正版'},
        ],
    },
    'psycho': {
        'cn': '惊魂记', 'en': 'Psycho', 'year': '1960',
        'director': '阿尔弗雷德·希区柯克 (Alfred Hitchcock)', 'country': '美国',
        'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '109分钟', 'douban': '9.0', 'imdb': '8.5',
        'synopsis': '女秘书玛丽昂携款潜逃，在暴风雨之夜住进了贝茨旅馆。年轻的老板诺曼·贝茨似乎有些古怪，而他的母亲则更加可怕。',
        'theme_analysis': '希区柯克用低成本黑白片创造了现代恐怖片的模板。淋浴场景虽然只有45秒，却永远改变了电影语言。影片探讨了人格分裂与母子关系的病态纠缠。',
        'viewing_guide': '### 最佳环境\n任何环境都适合，但建议在不受打扰的状态下观看。\n\n### 心理准备\n即使你知道结局，影片的悬疑氛围依然令人窒息。这是影史最精妙的叙事诡计之一。\n\n### 注意细节\n注意伯纳德·赫尔曼的弦乐配乐——它让淋浴场景的恐惧感提升了十倍。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'silence-of-lambs': {
        'cn': '沉默的羔羊', 'en': 'The Silence of the Lambs', 'year': '1991',
        'director': '乔纳森·戴米 (Jonathan Demme)', 'country': '美国',
        'genre': '犯罪 / 惊悚 / 恐怖', 'runtime': '118分钟', 'douban': '8.9', 'imdb': '8.6',
        'synopsis': 'FBI实习生克拉丽丝·史达琳被派去访问被囚禁的食人魔汉尼拔·莱克特，希望他能帮助抓捕连环杀手"水牛比尔"。',
        'theme_analysis': '唯一获得奥斯卡最佳影片的恐怖片。安东尼·霍普金斯的汉尼拔是影史最令人难忘的反派之一——他用文明的外表包裹了最野蛮的本质。',
        'viewing_guide': '### 最佳环境\n建议在安静的环境中观看，因为对话是影片的核心。\n\n### 心理准备\n影片的恐怖来自心理层面，而非血腥。汉尼拔的每一次出场都会让你屏住呼吸。\n\n### 注意细节\n注意霍普金斯的眨眼次数——他在整部电影中几乎没有眨眼，这增强了他的非人感。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'sixth-sense': {
        'cn': '第六感', 'en': 'The Sixth Sense', 'year': '1999',
        'director': 'M·奈特·沙马兰 (M. Night Shyamalan)', 'country': '美国',
        'genre': '剧情 / 悬疑 / 惊悚', 'runtime': '107分钟', 'douban': '8.9', 'imdb': '8.2',
        'synopsis': '儿童心理学家马尔科姆治疗一个能看到死人的小男孩科尔。随着治疗的深入，马尔科姆发现了自己不愿面对的真相。',
        'theme_analysis': '沙马兰的成名作，以影史最伟大的反转结局之一闻名。但影片的真正力量不在于反转，而在于对孤独、创伤与沟通失效的温柔探索。',
        'viewing_guide': '### 最佳环境\n如果你还不知道结局，请在完全不被剧透的状态下观看。这是一次只可能有一次的体验。\n\n### 心理准备\n影片的前半段是悲伤的，后半段是震撼的。准备好纸巾。\n\n### 注意细节\n注意红色元素的出现——它们标志着幽灵的存在。二刷时你会发现导演在所有的线索上都做到了公平。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'others': {
        'cn': '小岛惊魂', 'en': 'The Others', 'year': '2001',
        'director': '亚历杭德罗·阿梅纳瓦尔 (Alejandro Amenábar)', 'country': '美国/西班牙/法国/意大利',
        'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '101分钟', 'douban': '8.2', 'imdb': '7.6',
        'synopsis': '二战结束后，格蕾丝带着两个孩子住在泽西岛的一座大宅中。孩子们患有一种不能见光的怪病，而房子里似乎还住着"其他人"。',
        'theme_analysis': '心理恐怖与反转叙事的完美结合。妮可·基德曼的表演克制而有力，影片的氛围营造让人联想到《闪灵》——一座房子、一个女人、一种逐渐逼近的恐惧。',
        'viewing_guide': '### 最佳环境\n建议在阴天或雨天观看，影片的灰蓝色调会与环境融为一体。\n\n### 心理准备\n如果你还没有被剧透结局，你会获得一次绝佳的体验。即使知道结局，影片的氛围依然值得品味。\n\n### 注意细节\n注意光线和窗帘的运用——它们不仅是叙事元素，也是视觉隐喻。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'carrie': {
        'cn': '魔女嘉莉', 'en': 'Carrie', 'year': '1976',
        'director': '布莱恩·德·帕尔玛 (Brian De Palma)', 'country': '美国',
        'genre': '恐怖 / 剧情', 'runtime': '98分钟', 'douban': '7.5', 'imdb': '7.4',
        'synopsis': '内向的女高中生嘉莉拥有心灵感应能力，长期遭受母亲的宗教狂热控制和同学的霸凌。在毕业舞会上，一次恶作剧让她的愤怒彻底爆发。',
        'theme_analysis': '斯蒂芬·金第一部被改编的小说，也是校园恐怖片的鼻祖。影片探讨了青春期焦虑、宗教压抑与报复的毁灭性力量。结尾的舞会场景是影史最经典的复仇时刻。',
        'viewing_guide': '### 最佳环境\n适合在情绪平稳时观看，因为影片充满了压抑和悲伤。\n\n### 心理准备\n前半段令人心碎，后半段令人震惊。注意帕尔玛标志性的分屏技术。\n\n### 注意细节\n注意结尾的"手"——它是恐怖片史上最著名的 Jump Scare 之一。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'lighthouse': {
        'cn': '灯塔', 'en': 'The Lighthouse', 'year': '2019',
        'director': '罗伯特·艾格斯 (Robert Eggers)', 'country': '美国/加拿大',
        'genre': '恐怖 / 剧情 / 奇幻', 'runtime': '109分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '19世纪末，两位灯塔管理员被困在新英格兰的一座偏远小岛上。随着风暴的来临和补给的耗尽，他们的理智开始崩塌。',
        'theme_analysis': '黑白摄影、1.19:1的方形画幅、仿 period 的对白——《灯塔》是一部关于孤独与疯狂的视觉诗。威廉·达福和罗伯特·帕丁森的表演堪称疯狂的双人舞。',
        'viewing_guide': '### 最佳环境\n务必在大屏幕上观看，因为黑白摄影的每一帧都像一幅版画。\n\n### 心理准备\n影片极其压抑、嘈杂、令人不适。这不是娱乐，而是一次艺术体验。\n\n### 注意细节\n注意希腊神话的隐喻——达福的角色是普罗米修斯，帕丁森是普罗透斯。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'american-horror-story': {
        'cn': '美国恐怖故事', 'en': 'American Horror Story', 'year': '2011-',
        'director': '瑞恩·墨菲、布拉德·法尔查克', 'country': '美国',
        'genre': '恐怖 / 剧情 / 惊悚', 'runtime': '每集37-73分钟',
        'douban': '7.8（第一季）', 'imdb': '8.0',
        'synopsis': '每一季讲述不同的恐怖故事——凶宅、精神病院、女巫集会、畸形秀、旅馆……相同的演员班底饰演不同的角色。',
        'theme_analysis': '瑞恩·墨菲将恐怖类型与酷儿美学、社会议题结合，创造了独一无二的恐怖电视宇宙。每一季都是对美国不同历史创伤的隐喻性探索。',
        'viewing_guide': '### 最佳环境\n建议按季 binge-watch，因为每季都是一个完整的故事。\n\n### 心理准备\n推荐季数：S2《疯人院》（公认最佳）、S1《凶宅》、S3《女巫集会》、S8《启示录》。\n\n### 注意细节\n注意演员在不同季中的角色转换——这是本剧最大的乐趣之一。',
        'platforms': [
            {'name': 'Disney+', 'status': '🌐', 'note': 'Star板块（部分季）'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'stranger-things': {
        'cn': '怪奇物语', 'en': 'Stranger Things', 'year': '2016-',
        'director': '达菲兄弟 (The Duffer Brothers)', 'country': '美国',
        'genre': '科幻 / 恐怖 / 剧情', 'runtime': '每程42-150分钟',
        'douban': '8.9（第一季）', 'imdb': '8.7',
        'synopsis': '1980年代印第安纳州的小镇，一个小男孩神秘失踪。他的朋友、家人和当地警察在寻找过程中发现了涉及秘密政府实验和超自然力量的惊人真相。',
        'theme_analysis': '《怪奇物语》是对1980年代流行文化的深情致敬。它融合了斯皮尔伯格的儿童冒险、史蒂芬·金的恐怖和约翰·卡朋特的合成器配乐，创造了一代人的集体怀旧。',
        'viewing_guide': '### 最佳环境\n适合在周末 binge-watch，因为每季的结尾都令人欲罢不能。\n\n### 心理准备\n前几季质量最高，后几季有所下滑。建议至少看完前两季。\n\n### 注意细节\n注意配乐——它由80年代传奇合成器乐队 Survive 的成员凯尔·迪克森和迈克尔·斯坦创作。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '全球正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'it': {
        'cn': '小丑回魂', 'en': 'It', 'year': '2017',
        'director': '安德斯·穆斯切蒂 (Andy Muschietti)', 'country': '美国/加拿大',
        'genre': '恐怖 / 剧情', 'runtime': '135分钟',
        'douban': '7.4', 'imdb': '7.3',
        'synopsis': '缅因州德里镇，一群被霸凌的孩子组成了"窝囊废俱乐部"。他们发现小镇上频发的儿童失踪案与一个化身为小丑的远古邪恶存在有关。',
        'theme_analysis': '斯蒂芬·金最宏大的恐怖小说之一。影片不仅是一部恐怖片，更是一部关于童年友谊、成长创伤与集体勇气的成长史诗。',
        'viewing_guide': '### 最佳环境\n建议与朋友一起观看，因为部分场景较为恐怖。\n\n### 心理准备\n2017版比1990年的电视迷你剧更加黑暗和血腥。小丑潘尼怀斯的造型令人过目不忘。\n\n### 注意细节\n注意每个孩子的恐惧如何具象化——这是理解影片主题的关键。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
    },
    'pans-labyrinth': {
        'cn': '潘神的迷宫', 'en': 'Pan\'s Labyrinth', 'year': '2006',
        'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)', 'country': '西班牙/墨西哥',
        'genre': '奇幻 / 剧情 / 战争', 'runtime': '118分钟',
        'douban': '7.9', 'imdb': '8.2',
        'synopsis': '1944年西班牙，小女孩奥菲莉亚随母亲来到继父——一名残暴的法西斯军官——的军营。她在迷宫中发现了一个奇幻世界，但必须完成三个危险的任务才能证明自己是一位失踪公主的转世。',
        'theme_analysis': '德尔·托罗的黑暗童话杰作。影片将西班牙内战的历史创伤与奇幻叙事交织，探讨了暴力、无辜与想象力的救赎力量。结尾的解读至今仍有争议。',
        'viewing_guide': '### 最佳环境\n务必在画质最好的设备上观看，因为视觉效果和服装设计是影史顶级的。\n\n### 心理准备\n这不是一部儿童电影。影片中的现实暴力比奇幻怪物更令人不适。\n\n### 注意细节\n注意"潘神"的造型——它是德尔·托罗与道格·琼斯合作的经典角色之一。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
}


def update_card(slug, data):
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    if not os.path.exists(filepath):
        print(f"  Skip (file not found): {slug}")
        return
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    cn = data.get('cn', '')
    en = data.get('en', '')
    year = data.get('year', '')
    director = data.get('director', '')
    country = data.get('country', '')
    genre = data.get('genre', '')
    runtime = data.get('runtime', '')
    douban = data.get('douban', '')
    imdb = data.get('imdb', '')
    synopsis = data.get('synopsis', '')
    theme = data.get('theme_analysis', '')
    guide = data.get('viewing_guide', '')
    
    platforms = data.get('platforms', [])
    platform_lines = []
    for p in platforms:
        platform_lines.append(f"| {p['name']} | {p['status']} | {p['note']} |")
    platform_table = "\n".join(platform_lines)
    
    content = re.sub(r'\| 中文名 \| 《[^》]*》 \|', f'| 中文名 | 《{cn}》 |', content)
    content = re.sub(r'\| 英文名 \| .* \|', f'| 英文名 | {en} |', content)
    content = re.sub(r'\| 年份 \| .* \|', f'| 年份 | {year} |', content)
    content = re.sub(r'\| 导演 \| .* \|', f'| 导演 | {director} |', content)
    content = re.sub(r'\| 国家/地区 \| .* \|', f'| 国家/地区 | {country} |', content)
    content = re.sub(r'\| 类型 \| .* \|', f'| 类型 | {genre} |', content)
    content = re.sub(r'\| 片长 \| .* \|', f'| 片长 | {runtime} |', content)
    content = re.sub(r'\| 豆瓣评分 \| .* \|', f'| 豆瓣评分 | {douban} |', content)
    content = re.sub(r'\| IMDB评分 \| .* \|', f'| IMDB评分 | {imdb} |', content)
    
    content = re.sub(r'## 剧情简介\n\n.*?(?=\n## |$)', f'## 剧情简介\n\n{synopsis}', content, flags=re.DOTALL)
    
    if theme:
        content = re.sub(r'## 主题与孤独感分析\n\n.*?(?=\n## |$)', f'## 主题与孤独感分析\n\n{theme}', content, flags=re.DOTALL)
    
    if guide:
        content = re.sub(r'## 观影指导\n\n.*?(?=\n## |$)', f'## 观影指导\n\n{guide}', content, flags=re.DOTALL)
    
    if platform_table:
        content = re.sub(r'\| 平台 \| 状态 \| 备注 \|\n\|[^\n]*\|\n\|[^\n]*\|', 
                        f'| 平台 | 状态 | 备注 |\n|------|------|------|\n{platform_table}', 
                        content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"  Updated: {filepath}")


if __name__ == '__main__':
    print(f"Updating {len(FILM_DB)} film cards (Batch 2)...")
    for slug, data in FILM_DB.items():
        update_card(slug, data)
    print("\nDone!")
