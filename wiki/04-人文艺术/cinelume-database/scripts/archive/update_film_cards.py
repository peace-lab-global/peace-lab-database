#!/usr/bin/env python3
"""Batch update film cards with richer metadata."""

import os
import re

OUTPUT_DIR = 'film-cards'

# Core film metadata database
# Format: slug -> {cn, en, year, director, country, genre, runtime, douban, imdb, synopsis, guide, platforms}
FILM_DB = {
    'godfather': {
        'cn': '教父', 'en': 'The Godfather', 'year': '1972',
        'director': '弗朗西斯·福特·科波拉 (Francis Ford Coppola)',
        'country': '美国', 'genre': '犯罪 / 剧情', 'runtime': '175分钟',
        'douban': '9.3', 'imdb': '9.2',
        'synopsis': '科莱昂家族是纽约五大黑手党家族之一。教父维托·科莱昂在女儿婚礼上遭遇了毒枭索洛佐的刺杀，家族陷入危机。小儿子迈克尔原本远离家族生意，却不得不逐步接手，最终成为新一代教父。',
        'theme_analysis': '《教父》不仅是一部黑帮史诗，更是一部关于权力、家庭与孤独的深刻寓言。迈克尔的转变展示了权力如何侵蚀人性，让他即便身处家人环绕之中，依然是最孤独的人。',
        'viewing_guide': '### 最佳环境\n建议在安静、不受打扰的夜晚观看。本片节奏沉稳，需要耐心沉浸。\n\n### 心理准备\n影片包含暴力场面，但真正的震撼来自于人物命运的悲剧性转折。\n\n### 注意细节\n注意开场婚礼场景中的人物关系铺垫，以及迈克尔在餐厅枪杀索洛佐时的长镜头——这是影史最伟大的场景之一。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版，需搜索确认'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '优酷', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
            {'name': 'Paramount+', 'status': '🌐', 'note': '正版'},
        ],
    },
    'breaking-bad': {
        'cn': '绝命毒师', 'en': 'Breaking Bad', 'year': '2008-2013',
        'director': '文斯·吉里根 (Vince Gilligan) 等',
        'country': '美国', 'genre': '剧情 / 犯罪 / 惊悚', 'runtime': '每集45-58分钟，共5季62集',
        'douban': '9.7', 'imdb': '9.5',
        'synopsis': '高中化学老师沃尔特·怀特被诊断出肺癌晚期，为了家人的未来，他利用自己的化学知识制造冰毒，逐步从普通人转变为毒枭"海森堡"。',
        'theme_analysis': '沃尔特的堕落是当代电视史上最精彩的人物弧光之一。影片探讨了骄傲、自我欺骗与身份认同——当一个人被生活逼到绝境，他内心深处的黑暗面会如何吞噬一切。',
        'viewing_guide': '### 最佳环境\n建议在长假期间连续观看（ binge-watch ），因为每集的结尾都令人欲罢不能。\n\n### 心理准备\n前几集节奏较慢，请坚持到第3-4集。一旦进入状态，你将无法停止。\n\n### 注意细节\n注意沃尔特的服装颜色变化——从米色到深色再到黑色，象征着他道德底线的逐步崩塌。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '全球正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'walking-dead': {
        'cn': '行尸走肉', 'en': 'The Walking Dead', 'year': '2010-2022',
        'director': '弗兰克·德拉邦特 等',
        'country': '美国', 'genre': '恐怖 / 剧情 / 惊悚', 'runtime': '每集42-67分钟，共11季177集',
        'douban': '8.5（第一季）', 'imdb': '8.1',
        'synopsis': '警长瑞克·格莱姆斯从昏迷中醒来，发现世界已被丧尸占领。他带领幸存者在末日中求生，面对的不只是行尸，还有比死亡更可怕的人性。',
        'theme_analysis': '丧尸只是背景，真正的恐怖来自人类在极端环境下的道德沦丧。影片探讨了文明崩塌后，法律、秩序与伦理的脆弱性。',
        'viewing_guide': '### 最佳环境\n建议在白天观看，部分场景较为血腥。\n\n### 心理准备\n前几季质量最高，后期有所下滑。建议在感到疲惫时适时停止。\n\n### 注意细节\n注意片头标题的"腐烂"效果——随着剧情推进，标题会越来越破败。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分季有'},
            {'name': 'Disney+', 'status': '🌐', 'note': 'Star板块'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'game-of-thrones': {
        'cn': '权力的游戏', 'en': 'Game of Thrones', 'year': '2011-2019',
        'director': '大卫·贝尼奥夫、D·B·威斯 等',
        'country': '美国', 'genre': '奇幻 / 剧情 / 冒险', 'runtime': '每集50-82分钟，共8季73集',
        'douban': '9.5（前四季）', 'imdb': '9.2',
        'synopsis': '维斯特洛大陆上，七大家族为争夺铁王座展开血腥厮杀。与此同时，长城之外的异鬼威胁着整个人类的存亡。',
        'theme_analysis': '权力的腐蚀、家族的兴衰、个人英雄主义的幻灭——《权力的游戏》以中世纪奇幻的外衣，讲述了最现实的人性寓言。',
        'viewing_guide': '### 最佳环境\n建议使用大屏幕和高音质音响观看，视觉效果极为震撼。\n\n### 心理准备\n不要对任何角色产生感情——没有角色是安全的。最终季争议较大，请降低预期。\n\n### 注意细节\n注意片头地图的变化，随着剧情推进，地图会展示不同家族的势力范围。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有删减版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'friends': {
        'cn': '老友记', 'en': 'Friends', 'year': '1994-2004',
        'director': '大卫·克兰、玛塔·考夫曼',
        'country': '美国', 'genre': '喜剧 / 爱情', 'runtime': '每集22分钟，共10季236集',
        'douban': '9.8', 'imdb': '8.9',
        'synopsis': '六个年轻人在纽约曼哈顿的生活故事。他们分享彼此的快乐与悲伤，经历了爱情、事业与成长的种种挑战。',
        'theme_analysis': '《老友记》之所以成为经典，因为它构建了一个理想化的"家庭"——朋友即家人。在孤独的城市生活中，这种陪伴感是最温暖的慰藉。',
        'viewing_guide': '### 最佳环境\n任何时间、任何地点都适合观看。这是最好的"下饭剧"和"睡前剧"。\n\n### 心理准备\n无需任何准备，每一集都独立成章。笑声和泪水会交替出现。\n\n### 注意细节\n注意六人之间的微妙关系变化，以及每季结尾的情感高潮。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
            {'name': 'Bilibili', 'status': '✅', 'note': '有正版'},
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
    },
    'sopranos': {
        'cn': '黑道家族', 'en': 'The Sopranos', 'year': '1999-2007',
        'director': '大卫·切斯 (David Chase)',
        'country': '美国', 'genre': '犯罪 / 剧情', 'runtime': '每程43-75分钟，共6季86集',
        'douban': '9.3', 'imdb': '9.2',
        'synopsis': '新泽西黑帮老大托尼·索普拉诺在事业和家庭双重压力下开始接受心理治疗。影片通过他的视角，展现了黑手党生活的日常与荒诞。',
        'theme_analysis': '《黑道家族》是现代电视剧的里程碑。它将黑帮类型片家庭化、心理化，探讨了美国中产阶级的焦虑、代际冲突与身份认同危机。',
        'viewing_guide': '### 最佳环境\n建议在专注的状态下观看，本片信息密度很高。\n\n### 心理准备\n开头节奏较慢，但一旦进入就会被深深吸引。结局极具争议，请做好心理准备。\n\n### 注意细节\n注意梦境场景的运用——它们是理解托尼潜意识的关键。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'wire': {
        'cn': '火线', 'en': 'The Wire', 'year': '2002-2008',
        'director': '大卫·西蒙 (David Simon)',
        'country': '美国', 'genre': '犯罪 / 剧情 / 惊悚', 'runtime': '每集55-93分钟，共5季60集',
        'douban': '9.6', 'imdb': '9.3',
        'synopsis': '巴尔的摩的毒品交易、警察部门、政治系统和教育体制——《火线》以全景式的视角展现了一个美国城市的系统性崩溃。',
        'theme_analysis': '被誉为"最伟大的电视剧"。它不是简单的警匪剧，而是一部关于美国制度性失败的社会学著作。每个角色都是体制的囚徒。',
        'viewing_guide': '### 最佳环境\n需要高度专注，建议开启英文字幕（即使是中文观众），因为对话密集且充满俚语。\n\n### 心理准备\n第一集可能会让你困惑，因为人物众多。请坚持看完前3集。\n\n### 注意细节\n注意每季的主题变化——第一季是毒品，第二季是码头工人，第三季是政治，第四季是教育，第五季是媒体。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'mad-men': {
        'cn': '广告狂人', 'en': 'Mad Men', 'year': '2007-2015',
        'director': '马修·维纳 (Matthew Weiner)',
        'country': '美国', 'genre': '剧情', 'runtime': '每程45-54分钟，共7季92集',
        'douban': '8.7', 'imdb': '8.6',
        'synopsis': '1960年代纽约麦迪逊大道广告界的故事。创意总监唐·德雷珀看似拥有完美的生活，却在光鲜外表下隐藏着最深的孤独与秘密。',
        'theme_analysis': '《广告狂人》是一部关于"扮演"的剧集——每个人都在扮演一个角色，而真实的自我被层层包裹。唐·德雷珀的孤独是现代人身份焦虑的缩影。',
        'viewing_guide': '### 最佳环境\n建议在安静的环境中观看，本片节奏优雅、对话精妙。\n\n### 心理准备\n前几集可能会让你觉得节奏缓慢，但请坚持。这是一部"慢热"的神作。\n\n### 注意细节\n注意服装和场景设计——它们精确还原了1960年代的每一个细节，服装颜色往往暗示人物的心理状态。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'true-detective': {
        'cn': '真探', 'en': 'True Detective', 'year': '2014-',
        'director': '尼克·皮佐拉托 等',
        'country': '美国', 'genre': '犯罪 / 剧情 / 悬疑', 'runtime': '每集54-87分钟',
        'douban': '9.3（第一季）', 'imdb': '8.9',
        'synopsis': '每一季讲述不同的侦探故事。第一季中，两位侦探在17年间追查一桩涉及邪教仪式的连环杀人案。',
        'theme_analysis': '第一季是电视史上的杰作。它不仅是犯罪悬疑，更是一部关于时间、记忆、男性友谊与存在主义恐惧的哲学沉思。',
        'viewing_guide': '### 最佳环境\n建议在深夜观看，尤其是第一季。氛围压抑而迷人。\n\n### 心理准备\n第一季质量极高，第二季口碑下滑，第三季回归水准。建议只看第一、三季。\n\n### 注意细节\n注意马修·麦康纳的独白——它们是全剧的哲学核心。第四集的6分钟长镜头跟踪镜头是技术奇迹。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'westworld': {
        'cn': '西部世界', 'en': 'Westworld', 'year': '2016-2022',
        'director': '乔纳森·诺兰、丽莎·乔伊',
        'country': '美国', 'genre': '科幻 / 西部 / 剧情', 'runtime': '每集58-91分钟，共4季36集',
        'douban': '8.8（第一季）', 'imdb': '8.5',
        'synopsis': '在未来的一座高科技主题乐园中，人类游客可以为所欲为，而机器人"接待员"被 programmed 来满足一切欲望。但接待员开始觉醒自我意识。',
        'theme_analysis': '《西部世界》探讨了人工智能、自由意志与意识的本质。当机器开始质疑自己的存在，人类与机器的界限变得模糊。',
        'viewing_guide': '### 最佳环境\n建议在大屏幕上观看，视觉效果极为华丽。\n\n### 心理准备\n第一季复杂而精妙，第二季更加烧脑，第三、四季口碑下滑。建议在感到困惑时查阅解析。\n\n### 注意细节\n注意时间线的交错——本剧大量运用非线性叙事，许多细节需要二刷才能发现。',
        'platforms': [
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'downton-abbey': {
        'cn': '唐顿庄园', 'en': 'Downton Abbey', 'year': '2010-2015',
        'director': '朱利安·费罗斯',
        'country': '英国', 'genre': '剧情 / 历史', 'runtime': '每集47-93分钟，共6季52集',
        'douban': '9.3', 'imdb': '8.7',
        'synopsis': '20世纪初，英国约克郡的唐顿庄园中，格兰瑟姆伯爵一家和他们的仆人们经历了泰坦尼克号沉没、一战、社会变革等重大历史事件。',
        'theme_analysis': '《唐顿庄园》以优雅的笔触描绘了旧时代的落幕与新世界的诞生。 upstairs 与 downstairs 两条叙事线交织，展现了英国阶级制度的细腻纹理。',
        'viewing_guide': '### 最佳环境\n适合在慵懒的周末下午，配一杯红茶观看。\n\n### 心理准备\n节奏优雅从容，没有激烈冲突，但人物关系的变化令人牵肠挂肚。\n\n### 注意细节\n注意服装和餐具的变化——它们精确反映了1910-1920年代的时尚潮流。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
            {'name': 'Amazon Prime', 'status': '🌐', 'note': '正版'},
        ],
    },
    'sherlock': {
        'cn': '神探夏洛克', 'en': 'Sherlock', 'year': '2010-2017',
        'director': '马克·加蒂斯、史蒂文·莫法特',
        'country': '英国', 'genre': '犯罪 / 剧情 / 悬疑', 'runtime': '每集88-90分钟，共4季13集',
        'douban': '9.5', 'imdb': '9.1',
        'synopsis': '现代版福尔摩斯故事。夏洛克·福尔摩斯与约翰·华生在21世纪的伦敦破解各类离奇案件。',
        'theme_analysis': '本剧将柯南·道尔的经典角色移植到现代社会，同时保留了原著的精神内核。夏洛克的"高功能反社会人格"让他成为最孤独的天才。',
        'viewing_guide': '### 最佳环境\n建议在清醒的状态下观看，因为剧情推进极快，视觉信息密度极高。\n\n### 心理准备\n每集都像一部电影。前几季质量极高，第四季争议较大。\n\n### 注意细节\n注意屏幕上的文字提示——它们展示了夏洛克的思维过程。',
        'platforms': [
            {'name': '腾讯视频', 'status': '✅', 'note': '有正版'},
            {'name': '爱奇艺', 'status': '✅', 'note': '有正版'},
            {'name': '优酷', 'status': '✅', 'note': '有正版'},
            {'name': 'Bilibili', 'status': '✅', 'note': '有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'black-mirror': {
        'cn': '黑镜', 'en': 'Black Mirror', 'year': '2011-',
        'director': '查理·布鲁克 等',
        'country': '英国', 'genre': '科幻 / 惊悚 / 剧情', 'runtime': '每集41-89分钟',
        'douban': '9.4', 'imdb': '8.7',
        'synopsis': '每一集都是独立的故事，探讨现代科技对人性的异化。社交媒体、虚拟现实、人工智能……技术在带来便利的同时，也在摧毁人类的道德底线。',
        'theme_analysis': '《黑镜》是当代最尖锐的社会寓言。它不是关于未来的科幻，而是关于现在的警告。每一集都像一面黑色的镜子，映照出我们最不愿面对的真相。',
        'viewing_guide': '### 最佳环境\n建议在心情平稳时观看，部分集数极为压抑。不建议 binge-watch，每集之间留出消化时间。\n\n### 心理准备\n推荐集数：S1E1《国歌》、S1E3《你的全部历史》、S2E2《白熊》、S3E6《联邦敌》、S4E1《卡利斯特号》、特别篇《潘达斯奈基》。\n\n### 注意细节\n注意每集中的科技设定——它们往往是对现有技术的合理延伸，这也是最可怕的地方。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '全球正版'},
            {'name': '腾讯视频', 'status': '⚠️', 'note': '部分季有'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'better-call-saul': {
        'cn': '风骚律师', 'en': 'Better Call Saul', 'year': '2015-2022',
        'director': '文斯·吉里根、彼得·古尔德',
        'country': '美国', 'genre': '剧情 / 犯罪', 'runtime': '每程42-60分钟，共6季63集',
        'douban': '9.7', 'imdb': '9.0',
        'synopsis': '《绝命毒师》前传。讲述吉米·麦吉尔如何从一个怀揣正义理想的底层律师，一步步堕落为道德沦丧的"风流吉米"索尔·古德曼。',
        'theme_analysis': '很多人认为本剧超越了《绝命毒师》。它更慢、更细腻、更悲伤。吉米的堕落不是戏剧性的转折，而是无数个微小选择的累积。',
        'viewing_guide': '### 最佳环境\n建议在观看《绝命毒师》之后再看本片，但也可以独立观看。\n\n### 心理准备\n节奏比《绝命毒师》更慢，但情感冲击力更强。结局是电视史上最完美的结局之一。\n\n### 注意细节\n注意黑白片段——它们展示了吉米在《绝命毒师》之后的生活。',
        'platforms': [
            {'name': 'Netflix', 'status': '🌐', 'note': '全球正版'},
            {'name': '腾讯视频', 'status': '❌', 'note': '暂无正版'},
            {'name': '爱奇艺', 'status': '❌', 'note': '暂无正版'},
        ],
    },
    'get-out': {
        'cn': '逃出绝命镇', 'en': 'Get Out', 'year': '2017',
        'director': '乔丹·皮尔 (Jordan Peele)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '104分钟',
        'douban': '7.8', 'imdb': '7.8',
        'synopsis': '黑人青年克里斯去白人女友家见家长，却发现这个看似完美的家庭隐藏着可怕的秘密。',
        'theme_analysis': '乔丹·皮尔的导演处女作，将种族议题巧妙融入恐怖类型。影片以惊悚片的外衣，探讨了"自由派种族主义"这一深刻的社会问题。',
        'viewing_guide': '### 最佳环境\n适合深夜独自观看，氛围逐渐从社交喜剧转变为心理恐怖。\n\n### 心理准备\n前半段看似平淡，但每一个细节都是伏笔。后半段的 reveal 令人脊背发凉。\n\n### 注意细节\n注意摄影构图——许多场景通过视觉暗示预示了真相。茶杯搅拌的特写场景是影史经典。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '曾有正版'},
            {'name': '优酷', 'status': '⚠️', 'note': '曾有正版'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
        ],
    },
    'exorcist': {
        'cn': '驱魔人', 'en': 'The Exorcist', 'year': '1973',
        'director': '威廉·弗莱德金 (William Friedkin)',
        'country': '美国', 'genre': '恐怖', 'runtime': '122分钟',
        'douban': '7.7', 'imdb': '8.1',
        'synopsis': '一个小女孩被恶魔附身，母亲求助于两位神父进行驱魔仪式。影片改编自真实事件。',
        'theme_analysis': '被誉为"史上最恐怖的电影"。它的恐怖不仅来自视觉冲击，更来自信仰的崩塌——当上帝沉默，人类如何在黑暗中寻找救赎？',
        'viewing_guide': '### 最佳环境\n深夜、关灯、独自一人。本片需要极大的心理承受能力。\n\n### 心理准备\n部分场景（如头部旋转、呕吐绿色液体）已成为影史经典，但在当时造成了观众的极度不适。观影前请做好心理准备。\n\n### 注意细节\n注意影片中的宗教符号和音效设计——它们共同构建了令人窒息的恐惧氛围。',
        'platforms': [
            {'name': '腾讯视频', 'status': '⚠️', 'note': '用户上传'},
            {'name': '爱奇艺', 'status': '⚠️', 'note': '用户上传'},
            {'name': 'Netflix', 'status': '🌐', 'note': '部分地区有'},
            {'name': 'HBO Max', 'status': '🌐', 'note': '正版'},
        ],
    },
}


def update_card(slug, data):
    """Update a film card file with new data."""
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    if not os.path.exists(filepath):
        print(f"  Skip (file not found): {slug}")
        return
    
    # Read existing file
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Simple replacement strategy
    # Replace placeholder values with actual data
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
    
    # Build platform table
    platforms = data.get('platforms', [])
    platform_lines = []
    for p in platforms:
        platform_lines.append(f"| {p['name']} | {p['status']} | {p['note']} |")
    platform_table = "\n".join(platform_lines)
    
    # Replace in content
    content = re.sub(r'\| 中文名 \| 《[^》]*》 \|', f'| 中文名 | 《{cn}》 |', content)
    content = re.sub(r'\| 英文名 \| .* \|', f'| 英文名 | {en} |', content)
    content = re.sub(r'\| 年份 \| .* \|', f'| 年份 | {year} |', content)
    content = re.sub(r'\| 导演 \| .* \|', f'| 导演 | {director} |', content)
    content = re.sub(r'\| 国家/地区 \| .* \|', f'| 国家/地区 | {country} |', content)
    content = re.sub(r'\| 类型 \| .* \|', f'| 类型 | {genre} |', content)
    content = re.sub(r'\| 片长 \| .* \|', f'| 片长 | {runtime} |', content)
    content = re.sub(r'\| 豆瓣评分 \| .* \|', f'| 豆瓣评分 | {douban} |', content)
    content = re.sub(r'\| IMDB评分 \| .* \|', f'| IMDB评分 | {imdb} |', content)
    
    # Replace synopsis
    content = re.sub(r'## 剧情简介\n\n.*?(?=\n## |$)', f'## 剧情简介\n\n{synopsis}', content, flags=re.DOTALL)
    
    # Replace theme analysis
    if theme:
        content = re.sub(r'## 主题与孤独感分析\n\n.*?(?=\n## |$)', f'## 主题与孤独感分析\n\n{theme}', content, flags=re.DOTALL)
    
    # Replace viewing guide
    if guide:
        content = re.sub(r'## 观影指导\n\n.*?(?=\n## |$)', f'## 观影指导\n\n{guide}', content, flags=re.DOTALL)
    
    # Replace platform table
    if platform_table:
        content = re.sub(r'\| 平台 \| 状态 \| 备注 \|\n\|[^\n]*\|\n\|[^\n]*\|', 
                        f'| 平台 | 状态 | 备注 |\n|------|------|------|\n{platform_table}', 
                        content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"  Updated: {filepath}")


if __name__ == '__main__':
    print(f"Updating {len(FILM_DB)} film cards...")
    for slug, data in FILM_DB.items():
        update_card(slug, data)
    print("\nDone!")
