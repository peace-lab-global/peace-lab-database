#!/usr/bin/env python3
import os, re

OUTPUT_DIR = 'film-cards'

# Additional data for cards with 3-4 missing fields
EXTRA_DATA = {
    'a-quiet-place': {
        'year': '2018', 'en': 'A Quiet Place', 'director': '约翰·卡拉辛斯基 (John Krasinski)',
        'country': '美国', 'genre': '惊悚 / 恐怖', 'runtime': '90分钟', 'douban': '6.5', 'imdb': '7.5',
        'synopsis': '在一个被声音敏感怪物统治的世界中，阿伯特一家必须在绝对安静中生存。女儿瑞根失聪，父亲李试图保护家人，但最小的儿子因意外发出声音而被怪物杀死。当伊芙林怀孕即将分娩时，家庭的生存面临终极考验。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 寂静之地2\n- 降临',
    },
    'alien': {
        'year': '1979', 'en': 'Alien', 'director': '雷德利·斯科特 (Ridley Scott)',
        'country': '美国/英国', 'genre': '科幻 / 恐怖', 'runtime': '117分钟', 'douban': '8.2', 'imdb': '8.5',
        'synopsis': '商业飞船"诺斯特罗莫号"在返航途中接收到神秘信号，船员前往调查时带回了异形卵。异形在飞船中孵化并开始猎杀船员，仅剩的雷普利必须与这个完美的杀手在密闭空间中周旋。',
        'platforms': [{'name':'Disney+','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 异形2\n- 普罗米修斯',
    },
    'alien-isolation': {
        'year': '2014', 'en': 'Alien: Isolation', 'director': '游戏改编（非电影）',
        'country': '英国', 'genre': '科幻 / 恐怖 / 生存', 'runtime': '游戏', 'douban': '8.5', 'imdb': 'N/A',
        'synopsis': '《异形：隔离》是一款第一人称生存恐怖游戏，背景设定在《异形》事件15年后。阿曼达·雷普利（艾伦·雷普利之女）前往塞瓦斯托波尔空间站寻找母亲的下落，却发现空间站已被异形占领。',
        'platforms': [{'name':'Steam','status':'✅','note':'有正版'},{'name':'主机平台','status':'✅','note':'有正版'}],
        'related': '- 异形\n- 死亡空间',
    },
    'annabelle': {
        'year': '2014', 'en': 'Annabelle', 'director': '约翰·R·莱昂尼蒂 (John R. Leonetti)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '99分钟', 'douban': '6.3', 'imdb': '5.4',
        'synopsis': '新婚夫妇约翰和米娅收到了一个古董娃娃作为礼物。当他们的家被邪教入侵后，米娅发现这个娃娃似乎与超自然力量有关。随着恐怖的升级，他们必须寻求帮助来摆脱这个被诅咒的娃娃。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 招魂\n- 安娜贝尔：诞生',
    },
    'annihilation': {
        'year': '2018', 'en': 'Annihilation', 'director': '亚历克斯·加兰 (Alex Garland)',
        'country': '美国/英国', 'genre': '剧情 / 科幻 / 惊悚', 'runtime': '115分钟', 'douban': '7.2', 'imdb': '6.8',
        'synopsis': '生物学家莉娜的丈夫从神秘的"闪光"区域回来后生命垂危。她加入了一支全女性科考队进入"闪光"，发现那里的生物在发生奇怪的变异。随着深入，队员们一个接一个地消失或变异。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 机械姬\n- 降临',
    },
    'arrested-development': {
        'year': '2003-2019', 'en': 'Arrested Development', 'director': '米切尔·赫尔维茨',
        'country': '美国', 'genre': '喜剧', 'runtime': '每集22分钟，共5季', 'douban': '9.1', 'imdb': '8.7',
        'synopsis': '富有的布卢斯家族因父亲贪污被捕而破产，唯一"正常"的儿子迈克尔试图维持家族生意，但每个家庭成员都在拖后腿。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 办公室 (美版)\n- 我为喜剧狂',
    },
    'arrival': {
        'year': '2016', 'en': 'Arrival', 'director': '丹尼斯·维伦纽瓦 (Denis Villeneuve)',
        'country': '美国', 'genre': '剧情 / 科幻', 'runtime': '116分钟', 'douban': '7.8', 'imdb': '7.9',
        'synopsis': '十二艘外星飞船降临地球，语言学家露易丝·班克斯被招募去解读外星人的语言。在与外星人的交流过程中，她逐渐理解了他们的"环形"时间观——过去、现在和未来同时存在。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 星际穿越\n- 2001太空漫游',
    },
    'babadook': {
        'year': '2014', 'en': 'The Babadook', 'director': '詹妮弗·肯特 (Jennifer Kent)',
        'country': '澳大利亚/加拿大', 'genre': '恐怖 / 剧情 / 惊悚', 'runtime': '94分钟', 'douban': '6.5', 'imdb': '6.8',
        'synopsis': '单亲母亲阿米莉亚在丈夫去世七年后，儿子萨姆开始被一个名叫"巴巴杜"的怪物困扰。她必须面对自己的悲痛，才能保护儿子。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 鬼书\n- 遗传厄运',
    },
    'birds': {
        'year': '1963', 'en': 'The Birds', 'director': '阿尔弗雷德·希区柯克 (Alfred Hitchcock)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '119分钟', 'douban': '8.1', 'imdb': '7.7',
        'synopsis': '旧金山富家女米兰妮前往波德加湾小镇追求律师米契，却突然遭遇鸟类的集体攻击。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'腾讯视频','status':'⚠️','note':'用户上传'}],
        'related': '- 惊魂记\n- 群鸟',
    },
    'bridge': {
        'year': '2011-2018', 'en': 'Bron / Broen', 'director': '汉斯·罗森菲尔德',
        'country': '瑞典/丹麦', 'genre': '犯罪 / 悬疑 / 惊悚', 'runtime': '每集60分钟，共4季38集', 'douban': '9.0', 'imdb': '8.6',
        'synopsis': '瑞典和丹麦之间的厄勒海峡大桥上发现了一具尸体——上半身是瑞典政客，下半身是丹麦妓女。两国侦探必须合作破案。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分季'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 真探\n- 谋杀',
    },
    'buffy': {
        'year': '1997-2003', 'en': 'Buffy the Vampire Slayer', 'director': '乔斯·韦登',
        'country': '美国', 'genre': '动作 / 剧情 / 奇幻', 'runtime': '每集42分钟，共7季144集', 'douban': '8.4', 'imdb': '8.0',
        'synopsis': '高中生巴菲·萨默斯是"被选中的人"，她的使命是在加州小镇桑尼代尔猎杀吸血鬼和恶魔。',
        'platforms': [{'name':'Disney+','status':'🌐','note':'正版'},{'name':'Hulu','status':'🌐','note':'正版'}],
        'related': '- 吸血鬼猎人巴菲\n- 天使',
    },
    'carrie': {
        'year': '1976', 'en': 'Carrie', 'director': '布莱恩·德·帕尔玛 (Brian De Palma)',
        'country': '美国', 'genre': '恐怖 / 剧情', 'runtime': '98分钟', 'douban': '7.5', 'imdb': '7.4',
        'synopsis': '内向女高中生嘉莉拥有心灵感应能力，在毕业舞会上愤怒爆发。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 魔女嘉莉\n- 闪灵',
    },
    'childs-play': {
        'year': '1988', 'en': "Child's Play", 'director': '汤姆·霍兰德 (Tom Holland)',
        'country': '美国', 'genre': '恐怖 / 惊悚', 'runtime': '87分钟', 'douban': '6.9', 'imdb': '6.7',
        'synopsis': '杀人犯灵魂附身"好孩子"娃娃恰奇。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 鬼娃回魂\n- 安娜贝尔',
    },
    'cloverfield': {
        'year': '2008', 'en': 'Cloverfield', 'director': '马特·里夫斯 (Matt Reeves)',
        'country': '美国', 'genre': '科幻 / 恐怖 / 动作', 'runtime': '85分钟', 'douban': '7.3', 'imdb': '7.0',
        'synopsis': '一群年轻人在纽约参加告别派对时，突然遭遇了巨型怪物的袭击。影片以手持摄像机的视角记录了他们的逃亡。',
        'platforms': [{'name':'Paramount+','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 科洛弗档案\n- 环太平洋',
    },
    'crown': {
        'year': '2016-2023', 'en': 'The Crown', 'director': '彼得·摩根',
        'country': '英国', 'genre': '剧情 / 历史', 'runtime': '每集47-61分钟，共6季60集', 'douban': '9.3', 'imdb': '8.6',
        'synopsis': '英国女王伊丽莎白二世的统治生涯。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'}],
        'related': '- 王冠\n- 唐顿庄园',
    },
    'devils-rejects': {
        'year': '2005', 'en': "The Devil's Rejects", 'director': '罗布·赞比 (Rob Zombie)',
        'country': '美国', 'genre': '恐怖 / 犯罪', 'runtime': '107分钟', 'douban': '6.8', 'imdb': '6.8',
        'synopsis': '变态杀人家庭Firefly家族逃亡，警长誓言追捕。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Tubi','status':'🌐','note':'免费观看'}],
        'related': '- 千尸屋\n- 德州电锯杀人狂',
    },
    'dont-breathe': {
        'year': '2016', 'en': "Don't Breathe", 'director': '费德·阿尔瓦雷兹 (Fede Alvarez)',
        'country': '美国', 'genre': '恐怖 / 惊悚 / 犯罪', 'runtime': '88分钟', 'douban': '7.2', 'imdb': '7.1',
        'synopsis': '三个年轻窃贼闯入一位盲退伍老兵家中行窃，却发现这位老人远比他们想象的更危险。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 屏住呼吸\n- 蛛丝马迹',
    },
    'evil-dead': {
        'year': '1981', 'en': 'The Evil Dead', 'director': '山姆·雷米 (Sam Raimi)',
        'country': '美国', 'genre': '恐怖', 'runtime': '85分钟', 'douban': '7.1', 'imdb': '7.4',
        'synopsis': '五个年轻人去田纳西州的小木屋度假，在地下室发现了一本叫做"Necronomicon"的死灵之书，唤醒了森林中的恶灵。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Tubi','status':'🌐','note':'免费观看'}],
        'related': '- 鬼玩人\n- 鬼玩人2',
    },
    'ex-machina': {
        'year': '2014', 'en': 'Ex Machina', 'director': '亚历克斯·加兰 (Alex Garland)',
        'country': '英国', 'genre': '科幻 / 悬疑 / 惊悚', 'runtime': '108分钟', 'douban': '7.6', 'imdb': '7.7',
        'synopsis': '程序员迦勒被选中到亿万富翁内森的偏远别墅中，测试他最新发明的人工智能机器人艾娃。随着测试的进行，迦勒发现艾娃不仅通过了图灵测试，还在精心策划一场逃亡。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 机械姬\n- 她',
    },
    'exorcist': {
        'year': '1973', 'en': 'The Exorcist', 'director': '威廉·弗莱德金 (William Friedkin)',
        'country': '美国', 'genre': '恐怖', 'runtime': '122分钟', 'douban': '8.1', 'imdb': '8.1',
        'synopsis': '一个小女孩被恶魔附身，母亲求助于两位神父进行驱魔仪式。影片改编自真实事件。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'}],
        'related': '- 驱魔人\n- 鬼哭神嚎',
    },
    'family-guy': {
        'year': '1999-', 'en': 'Family Guy', 'director': '塞思·麦克法兰',
        'country': '美国', 'genre': '喜剧 / 动画', 'runtime': '每集22分钟', 'douban': '8.5', 'imdb': '8.2',
        'synopsis': '罗德岛州的格里芬一家——愚蠢的彼得、贤妻露易丝、被忽视的女儿梅格、天才儿子斯图威和会说话的狗布莱恩的荒诞日常。',
        'platforms': [{'name':'Disney+','status':'🌐','note':'正版（部分季）'},{'name':'Hulu','status':'🌐','note':'正版'}],
        'related': '- 恶搞之家\n- 美国老爸',
    },
    'fly': {
        'year': '1986', 'en': 'The Fly', 'director': '大卫·柯南伯格 (David Cronenberg)',
        'country': '美国/加拿大', 'genre': '科幻 / 恐怖', 'runtime': '96分钟', 'douban': '7.5', 'imdb': '7.6',
        'synopsis': '科学家塞斯·布朗多发明了一台传送机，但在一次实验中，一只苍蝇进入了传送舱。塞斯开始与苍蝇的DNA融合，逐渐变成了一个怪物。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 变蝇人\n- 录像带谋杀案',
    },
    'frankenstein': {
        'year': '1931', 'en': 'Frankenstein', 'director': '詹姆斯·惠尔 (James Whale)',
        'country': '美国', 'genre': '恐怖 / 科幻', 'runtime': '70分钟', 'douban': '7.9', 'imdb': '7.8',
        'synopsis': '科学家亨利·弗兰肯斯坦用尸体拼凑创造生命，但他的造物——一个被误解的怪物——成为了社会的弃儿。',
        'platforms': [{'name':'YouTube','status':'🌐','note':'用户上传'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 弗兰肯斯坦\n- 科学怪人的新娘',
    },
    'friday-13th': {
        'year': '1980', 'en': 'Friday the 13th', 'director': '肖恩·S·坎宁安 (Sean S. Cunningham)',
        'country': '美国', 'genre': '恐怖 / 惊悚', 'runtime': '95分钟', 'douban': '6.3', 'imdb': '6.4',
        'synopsis': '水晶湖夏令营重新开放，但一个神秘的杀手开始逐一杀害营地辅导员。传说中的"十三号星期五"诅咒似乎成真了。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 十三号星期五\n- 万圣节',
    },
    'get-out': {
        'year': '2017', 'en': 'Get Out', 'director': '乔丹·皮尔 (Jordan Peele)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '104分钟', 'douban': '7.8', 'imdb': '7.8',
        'synopsis': '黑人青年克里斯去白人女友家见家长，却发现这个看似完美的家庭隐藏着可怕的秘密。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 逃出绝命镇\n- 我们',
    },
    'godfather': {
        'year': '1972', 'en': 'The Godfather', 'director': '弗朗西斯·福特·科波拉 (Francis Ford Coppola)',
        'country': '美国', 'genre': '犯罪 / 剧情', 'runtime': '175分钟', 'douban': '9.3', 'imdb': '9.2',
        'synopsis': '科莱昂家族是纽约五大黑手党家族之一。教父维托·科莱昂在女儿婚礼上遭遇了毒枭索洛佐的刺杀，家族陷入危机。小儿子迈克尔原本远离家族生意，却不得不逐步接手，最终成为新一代教父。',
        'platforms': [{'name':'腾讯视频','status':'⚠️','note':'曾有正版'},{'name':'Paramount+','status':'🌐','note':'正版'}],
        'related': '- 教父\n- 教父2',
    },
    'gomorrah': {
        'year': '2014-2021', 'en': 'Gomorrah', 'director': '斯特法诺·索利马等',
        'country': '意大利', 'genre': '犯罪 / 剧情 / 惊悚', 'runtime': '每集50-55分钟，共5季58集', 'douban': '8.8', 'imdb': '8.7',
        'synopsis': '那不勒斯卡莫拉黑手党萨瓦斯塔诺家族的故事。西罗·狄马乔从一个底层士兵逐步崛起，成为掌控一切的"不朽者"。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'},{'name':'HBO Max','status':'🌐','note':'部分季'}],
        'related': '- 格莫拉\n- Suburra',
    },
    'gravity': {
        'year': '2013', 'en': 'Gravity', 'director': '阿方索·卡隆 (Alfonso Cuaron)',
        'country': '美国/英国/墨西哥', 'genre': '科幻 / 惊悚 / 冒险', 'runtime': '91分钟', 'douban': '7.9', 'imdb': '7.7',
        'synopsis': '宇航员瑞安·斯通博士在哈勃望远镜维修任务中遭遇卫星碎片撞击，与搭档马特·科沃斯基失散后独自在太空中漂流求生。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 地心引力\n- 星际穿越',
    },
    'halloween': {
        'year': '1978', 'en': 'Halloween', 'director': '约翰·卡朋特 (John Carpenter)',
        'country': '美国', 'genre': '恐怖 / 惊悚', 'runtime': '91分钟', 'douban': '7.1', 'imdb': '7.7',
        'synopsis': '迈克尔·迈尔斯在万圣节之夜从精神病院逃脱，回到故乡哈顿菲尔德，开始了一场无差别的屠杀。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 万圣节\n- 十三号星期五',
    },
    'hannibal': {
        'year': '2013-2015', 'en': 'Hannibal', 'director': '布莱恩·富勒',
        'country': '美国', 'genre': '犯罪 / 剧情 / 惊悚', 'runtime': '每集44分钟，共3季39集', 'douban': '8.7', 'imdb': '8.5',
        'synopsis': 'FBI探员威尔·格雷厄姆与精神科医生汉尼拔·莱克特之间的关系，从合作到对峙。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 汉尼拔\n- 沉默的羔羊',
    },
    'haunting-of-bly-manor': {
        'year': '2020', 'en': 'The Haunting of Bly Manor', 'director': '迈克·弗拉纳根',
        'country': '美国', 'genre': '恐怖 / 剧情 / 爱情', 'runtime': '每集46-66分钟，共9集', 'douban': '7.5', 'imdb': '7.4',
        'synopsis': '一名美国保姆来到英国乡村的布莱庄园照顾两个孩子，却发现庄园被幽灵困扰。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'}],
        'related': '- 鬼庄园\n- 螺丝在拧紧',
    },
    'haunting-of-hill-house': {
        'year': '2018', 'en': 'The Haunting of Hill House', 'director': '迈克·弗拉纳根',
        'country': '美国', 'genre': '恐怖 / 剧情 / 悬疑', 'runtime': '每集42-71分钟，共10集', 'douban': '8.6', 'imdb': '8.6',
        'synopsis': '五个兄弟姐妹在童年时经历了鬼屋的恐怖，成年后再次被召集回那座房子。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'}],
        'related': '- 鬼入侵\n- 鬼庄园',
    },
    'hereditary': {
        'year': '2018', 'en': 'Hereditary', 'director': '阿里·艾斯特 (Ari Aster)',
        'country': '美国', 'genre': '恐怖 / 剧情 / 悬疑', 'runtime': '127分钟', 'douban': '7.3', 'imdb': '7.3',
        'synopsis': '格雷厄姆家族在祖母艾伦去世后，开始经历一系列超自然现象。女儿查理的意外死亡让家庭陷入崩溃，而母亲安妮逐渐发现家族隐藏着一个可怕的秘密。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 遗传厄运\n- 仲夏夜惊魂',
    },
    'insidious': {
        'year': '2010', 'en': 'Insidious', 'director': '温子仁 (James Wan)',
        'country': '美国', 'genre': '恐怖 / 惊悚', 'runtime': '103分钟', 'douban': '7.6', 'imdb': '6.8',
        'synopsis': '道尔顿·兰伯特在阁楼中摔倒后陷入昏迷，医生无法找到生理原因。他的父母开始经历超自然现象，并求助于超自然专家伊莉斯。伊莉丝发现道尔顿的灵魂被困在了一个叫做"The Further"的维度中。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 潜伏\n- 招魂',
    },
    'invisible-man': {
        'year': '2020', 'en': 'The Invisible Man', 'director': '雷·沃纳尔 (Leigh Whannell)',
        'country': '美国/澳大利亚', 'genre': '恐怖 / 科幻 / 惊悚', 'runtime': '124分钟', 'douban': '7.1', 'imdb': '7.1',
        'synopsis': '塞西莉亚从虐待关系中逃脱，但前男友自杀后，她开始被一个看不见的存在跟踪。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'}],
        'related': '- 隐形人\n- 升级',
    },
    'it': {
        'year': '2017', 'en': 'It', 'director': '安德斯·穆斯切蒂 (Andres Muschietti)',
        'country': '美国', 'genre': '恐怖 / 剧情', 'runtime': '135分钟', 'douban': '7.4', 'imdb': '7.3',
        'synopsis': '缅因州德里镇，七个孩子组成了"失败者俱乐部"，对抗一个以他们最深恐惧为食的邪恶小丑潘尼怀斯。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'}],
        'related': '- 小丑回魂\n- 它：第二章',
    },
    'it-follows': {
        'year': '2014', 'en': 'It Follows', 'director': '大卫·罗伯特·米切尔 (David Robert Mitchell)',
        'country': '美国', 'genre': '恐怖 / 悬疑', 'runtime': '100分钟', 'douban': '6.4', 'imdb': '6.8',
        'synopsis': '少女杰伊被诅咒，一个缓慢但不可阻挡的存在会永远跟随她。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 它在身后\n- 女巫',
    },
    'jaws': {
        'year': '1975', 'en': 'Jaws', 'director': '史蒂文·斯皮尔伯格 (Steven Spielberg)',
        'country': '美国', 'genre': '惊悚 / 冒险', 'runtime': '124分钟', 'douban': '7.8', 'imdb': '8.1',
        'synopsis': '艾米蒂岛被大白鲨威胁，警长布罗迪等人联手追捕。',
        'platforms': [{'name':'腾讯视频','status':'✅','note':'有正版'},{'name':'爱奇艺','status':'✅','note':'有正版'}],
        'related': '- 大白鲨\n- 深渊',
    },
    'ju-on-the-grudge': {
        'year': '2002', 'en': 'Ju-on: The Grudge', 'director': '清水崇 (Takashi Shimizu)',
        'country': '日本', 'genre': '恐怖', 'runtime': '92分钟', 'douban': '7.6', 'imdb': '6.7',
        'synopsis': '怨气弥漫的空房子，每一个进入者都无法逃脱。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 咒怨\n- 咒怨：录像带版',
    },
    'kairo--pulse': {
        'year': '2001', 'en': 'Kairo / Pulse', 'director': '黑泽清 (Kiyoshi Kurosawa)',
        'country': '日本', 'genre': '恐怖 / 科幻 / 奇幻', 'runtime': '119分钟', 'douban': '7.3', 'imdb': '6.5',
        'synopsis': '网络时代的孤独寓言。当人类一个个消失，只剩下幽灵在网络上游荡，科技让孤独变得更加绝望。',
        'platforms': [{'name':'Criterion Channel','status':'🌐','note':'正版'}],
        'related': '- 回路\n- 午夜凶铃',
    },
    'last-of-us': {
        'year': '2023-', 'en': 'The Last of Us', 'director': '克雷格·马津、尼尔·德拉柯曼',
        'country': '美国', 'genre': '剧情 / 动作 / 恐怖', 'runtime': '每集43-81分钟', 'douban': '9.1', 'imdb': '8.7',
        'synopsis': '真菌感染将人类变成怪物，走私者乔尔护送免疫少女艾莉穿越美国废墟。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'全球正版'}],
        'related': '- 最后生还者\n- 行尸走肉',
    },
    'lighthouse': {
        'year': '2019', 'en': 'The Lighthouse', 'director': '罗伯特·艾格斯 (Robert Eggers)',
        'country': '美国/加拿大', 'genre': '恐怖 / 悬疑 / 惊悚 / 奇幻', 'runtime': '109分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '1890年代，两位灯塔看守人托马斯·维克和埃弗拉姆·温斯洛在新英格兰的一座偏远岛屿上工作。暴风雨将他们困在岛上，孤独、酒精和幻觉逐渐侵蚀了他们的理智。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 灯塔\n- 女巫',
    },
    'midnight-mass': {
        'year': '2021', 'en': 'Midnight Mass', 'director': '迈克·弗拉纳根',
        'country': '美国', 'genre': '恐怖 / 剧情 / 悬疑', 'runtime': '每集60-72分钟，共7集', 'douban': '8.0', 'imdb': '7.7',
        'synopsis': '一个被定罪的投资银行家回到偏远的克罗克特岛，与此同时，一位神秘的年轻牧师带来了奇迹——以及恐怖。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'}],
        'related': '- 午夜弥撒\n- 鬼入侵',
    },
    'midsommar': {
        'year': '2019', 'en': 'Midsommar', 'director': '阿里·艾斯特 (Ari Aster)',
        'country': '美国/瑞典', 'genre': '恐怖 / 剧情 / 悬疑', 'runtime': '148分钟', 'douban': '7.1', 'imdb': '7.1',
        'synopsis': '丹妮在家人自杀后随男友去瑞典参加仲夏节，却发现这个看似和平的公社隐藏着可怕的仪式。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 仲夏夜惊魂\n- 遗传厄运',
    },
    'mist': {
        'year': '2007', 'en': 'The Mist', 'director': '弗兰克·德拉邦特 (Frank Darabont)',
        'country': '美国', 'genre': '恐怖 / 科幻 / 惊悚', 'runtime': '126分钟', 'douban': '8.0', 'imdb': '7.1',
        'synopsis': '小镇被神秘的迷雾笼罩，雾中隐藏着可怕的生物。一群被困在超市中的人必须面对外部威胁和内部的恐慌。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 迷雾\n- 肖申克的救赎',
    },
    'money-heist': {
        'year': '2017-2021', 'en': 'Money Heist / La Casa de Papel', 'director': '亚历克斯·皮纳',
        'country': '西班牙', 'genre': '犯罪 / 动作 / 惊悚', 'runtime': '每集67-80分钟，共5季', 'douban': '8.3', 'imdb': '8.2',
        'synopsis': '一名神秘的"教授"招募了一群罪犯，计划抢劫西班牙皇家造币厂。他们不仅要对抗警方，还要面对内部的背叛。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'全球正版'}],
        'related': '- 纸钞屋\n- 精英部队',
    },
    'moon': {
        'year': '2009', 'en': 'Moon', 'director': '邓肯·琼斯 (Duncan Jones)',
        'country': '英国/美国', 'genre': '剧情 / 科幻 / 悬疑', 'runtime': '97分钟', 'douban': '8.5', 'imdb': '7.8',
        'synopsis': '宇航员山姆·贝尔在月球基地工作了三年，即将完成任期返回地球。但在一次事故后，他发现基地中还有另一个"自己"——一个克隆人。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 月球\n- 2001太空漫游',
    },
    'night-of-living-dead': {
        'year': '1968', 'en': 'Night of the Living Dead', 'director': '乔治·A·罗梅罗 (George A. Romero)',
        'country': '美国', 'genre': '恐怖', 'runtime': '96分钟', 'douban': '7.3', 'imdb': '7.9',
        'synopsis': '一群陌生人被困在宾夕法尼亚州的一座农舍中，外面被复活的死人包围。他们必须合作求生，但内部的猜忌比外部的丧尸更致命。',
        'platforms': [{'name':'YouTube','status':'🌐','note':'公共领域免费'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 活死人之夜\n- 活死人黎明',
    },
    'nightmare-on-elm-street': {
        'year': '1984', 'en': 'A Nightmare on Elm Street', 'director': '韦斯·克雷文 (Wes Craven)',
        'country': '美国', 'genre': '恐怖 / 奇幻', 'runtime': '91分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '榆树街的青少年们在梦中被一个烧伤脸的怪人弗莱迪·克鲁格追杀。如果在梦中死去，现实中也会死亡。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 猛鬼街\n- 惊声尖叫',
    },
    'noroi-the-curse': {
        'year': '2005', 'en': 'Noroi: The Curse', 'director': '白石晃士 (Koji Shiraishi)',
        'country': '日本', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '115分钟', 'douban': '7.6', 'imdb': '7.0',
        'synopsis': '纪录片导演小林雅文调查了一系列与神秘仪式有关的超自然死亡事件。随着调查深入，他发现所有线索都指向了一个名为"铁男"的灵异媒介和一个被封印的恶魔。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'}],
        'related': '- 灵异咒\n- 怪谈新耳袋',
    },
    'nosferatu': {
        'year': '1922', 'en': 'Nosferatu', 'director': 'F·W·茂瑙 (F.W. Murnau)',
        'country': '德国', 'genre': '恐怖 / 奇幻', 'runtime': '94分钟', 'douban': '8.4', 'imdb': '7.9',
        'synopsis': '房地产经纪人发现客户奥洛克伯爵是吸血鬼。',
        'platforms': [{'name':'YouTube','status':'🌐','note':'公共领域免费'},{'name':'Criterion Channel','status':'🌐','note':'正版修复版'}],
        'related': '- 诺斯费拉图\n- 德古拉',
    },
    'office-uk': {
        'year': '2001-2003', 'en': 'The Office (UK)', 'director': '瑞奇·热维斯、斯蒂芬·默钱特',
        'country': '英国', 'genre': '喜剧', 'runtime': '每集23-30分钟，共2季12集+特别篇', 'douban': '9.0', 'imdb': '8.5',
        'synopsis': '斯劳分公司经理大卫·布伦特以伪纪录片的形式展示了办公室的日常。',
        'platforms': [{'name':'BBC iPlayer','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 办公室 (英版)\n- 办公室 (美版)',
    },
    'office-us': {
        'year': '2005-2013', 'en': 'The Office (US)', 'director': '格雷格·丹尼尔斯',
        'country': '美国', 'genre': '喜剧', 'runtime': '每集22-42分钟，共9季201集', 'douban': '9.3', 'imdb': '9.0',
        'synopsis': '斯克兰顿纸业分公司的伪纪录片日常。',
        'platforms': [{'name':'Peacock','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 办公室 (美版)\n- 公园与游憩',
    },
    'on-the-nature-of-daylight': {
        'year': '2004', 'en': 'On the Nature of Daylight', 'director': '马克斯·里希特（音乐作品）',
        'country': '英国', 'genre': '当代古典 / 电影配乐', 'runtime': '6分钟', 'douban': '9.2', 'imdb': 'N/A',
        'synopsis': '马克斯·里希特创作的一首弦乐作品，因其在电影《禁闭岛》《降临》《守望尘世》中的使用而广为人知。这首曲子以极简的和声变化和深沉的情感力量著称。',
        'platforms': [{'name':'Spotify','status':'✅','note':'有正版'},{'name':'Apple Music','status':'✅','note':'有正版'}],
        'related': '- On the Nature of Daylight\n- 守望尘世',
    },
    'others': {
        'year': '2001', 'en': 'The Others', 'director': '亚历杭德罗·阿梅纳瓦尔 (Alejandro Amenabar)',
        'country': '西班牙/美国/法国/意大利', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '104分钟', 'douban': '8.2', 'imdb': '7.6',
        'synopsis': '二战后，格蕾丝带着两个对光敏感的孩子住在泽西岛的一座大宅中。她雇佣了三个仆人，但家中开始发生奇怪的事情——孩子们声称看到了"其他人"。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 小岛惊魂\n- 第六感',
    },
    'pans-labyrinth': {
        'year': '2006', 'en': "Pan's Labyrinth", 'director': '吉尔莫·德尔·托罗 (Guillermo del Toro)',
        'country': '墨西哥/西班牙', 'genre': '剧情 / 奇幻 / 战争', 'runtime': '118分钟', 'douban': '7.9', 'imdb': '8.2',
        'synopsis': '1944年的西班牙，小女孩奥菲丽娅随母亲来到继父——法西斯上尉维达尔的驻地。她在迷宫中发现了一个奇幻世界，潘神告诉她，她是地下王国的公主，必须完成三个任务才能回归。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 潘神的迷宫\n- 鬼童院',
    },
    'paranormal-activity': {
        'year': '2007', 'en': 'Paranormal Activity', 'director': '奥伦·佩利 (Oren Peli)',
        'country': '美国', 'genre': '恐怖 / 悬疑', 'runtime': '86分钟', 'douban': '6.8', 'imdb': '6.3',
        'synopsis': '情侣凯蒂和米奇搬进新家后，发现家中存在超自然现象。米奇用摄像机记录下了一切——夜间门自行移动、脚步声、恶魔的低语。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 鬼影实录\n- 灵动：鬼影实录2',
    },
    'psycho': {
        'year': '1960', 'en': 'Psycho', 'director': '阿尔弗雷德·希区柯克 (Alfred Hitchcock)',
        'country': '美国', 'genre': '悬疑 / 惊悚 / 恐怖', 'runtime': '109分钟', 'douban': '9.0', 'imdb': '8.5',
        'synopsis': '玛丽昂·克兰携公款潜逃，在贝茨汽车旅馆过夜。旅馆老板诺曼·贝茨似乎受到他母亲的控制。当玛丽昂在淋浴时被杀害后，私家侦探和玛丽昂的家人开始寻找她的下落。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Peacock','status':'🌐','note':'正版'}],
        'related': '- 惊魂记\n- 精神病患者',
    },
    'q': {
        'year': '2001', 'en': 'Visitor Q', 'director': '三池崇史 (Takashi Miike)',
        'country': '日本', 'genre': '喜剧 / 剧情 / 恐怖', 'runtime': '84分钟', 'douban': '7.4', 'imdb': '6.9',
        'synopsis': '一个神秘的无名访客来到一个完全 dysfunctional 的日本家庭。父亲是被欺凌的记者，母亲是妓女，儿子是校园暴力的受害者，女儿则是离家出走的少女。访客用极端的方式"修复"了这个家庭。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 拜访者Q\n- 切肤之爱',
    },
    'ring': {
        'year': '1998', 'en': 'Ringu', 'director': '中田秀夫 (Hideo Nakata)',
        'country': '日本', 'genre': '恐怖 / 悬疑', 'runtime': '96分钟', 'douban': '7.6', 'imdb': '7.2',
        'synopsis': '诅咒录像带的传播需要一个人独自观看，然后等待七天后的死亡。',
        'platforms': [{'name':'Bilibili','status':'⚠️','note':'4K修复版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 午夜凶铃\n- 鬼来电',
    },
    'ringu': {
        'year': '1998', 'en': 'Ringu', 'director': '中田秀夫 (Hideo Nakata)',
        'country': '日本', 'genre': '恐怖 / 悬疑', 'runtime': '96分钟', 'douban': '7.6', 'imdb': '7.2',
        'synopsis': '诅咒录像带的传播需要一个人独自观看，然后等待七天后的死亡。',
        'platforms': [{'name':'Bilibili','status':'⚠️','note':'4K修复版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 午夜凶铃\n- 鬼来电',
    },
    'rosemarys-baby': {
        'year': '1968', 'en': "Rosemary's Baby", 'director': '罗曼·波兰斯基 (Roman Polanski)',
        'country': '美国', 'genre': '恐怖 / 剧情', 'runtime': '137分钟', 'douban': '8.2', 'imdb': '8.0',
        'synopsis': '年轻妻子罗斯玛丽搬到新公寓后怀孕，但她开始怀疑邻居们是一个邪教组织，想要夺走她的孩子。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 罗斯玛丽的婴儿\n- 驱魔人',
    },
    'saw': {
        'year': '2004', 'en': 'Saw', 'director': '温子仁 (James Wan)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '103分钟', 'douban': '7.7', 'imdb': '7.6',
        'synopsis': '两个陌生人在一个肮脏的浴室中醒来，发现他们被"竖锯"绑架。他们必须在限定时间内完成任务，否则都会死亡。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 电锯惊魂\n- 电锯惊魂2',
    },
    'scream': {
        'year': '1996', 'en': 'Scream', 'director': '韦斯·克雷文 (Wes Craven)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 喜剧', 'runtime': '111分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '小镇上出现了一个模仿恐怖电影情节的连环杀手"鬼脸"。女主角西德尼在好友和记者的帮助下，试图揭开杀手的真面目。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 惊声尖叫\n- 惊声尖叫2',
    },
    'sherlock': {
        'year': '2010-2017', 'en': 'Sherlock', 'director': '马克·加蒂斯、史蒂文·莫法特',
        'country': '英国', 'genre': '剧情 / 悬疑 / 犯罪', 'runtime': '每集88-90分钟，共4季13集', 'douban': '9.1', 'imdb': '9.1',
        'synopsis': '现代版福尔摩斯故事。夏洛克·福尔摩斯与约翰·华生在21世纪的伦敦破解各类离奇案件。',
        'platforms': [{'name':'BBC iPlayer','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 神探夏洛克\n- 基本演绎法',
    },
    'silence-of-lambs': {
        'year': '1991', 'en': 'The Silence of the Lambs', 'director': '乔纳森·戴米 (Jonathan Demme)',
        'country': '美国', 'genre': '犯罪 / 剧情 / 惊悚', 'runtime': '118分钟', 'douban': '8.9', 'imdb': '8.6',
        'synopsis': 'FBI实习生克拉丽丝·史达琳被派去访问被监禁的食人魔汉尼拔·莱克特，希望他能帮助抓住连环杀手"水牛比尔"。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 沉默的羔羊\n- 汉尼拔',
    },
    'simpsons': {
        'year': '1989-', 'en': 'The Simpsons', 'director': '马特·格勒宁',
        'country': '美国', 'genre': '喜剧 / 动画', 'runtime': '每集22分钟', 'douban': '9.1', 'imdb': '8.7',
        'synopsis': '春田镇的辛普森一家——荷马、玛吉、巴特、丽莎和玛吉的荒诞日常。',
        'platforms': [{'name':'Disney+','status':'🌐','note':'全球正版'},{'name':'腾讯视频','status':'⚠️','note':'部分季'}],
        'related': '- 辛普森一家\n- 恶搞之家',
    },
    'sinister': {
        'year': '2012', 'en': 'Sinister', 'director': '斯科特·德瑞克森 (Scott Derrickson)',
        'country': '美国/英国', 'genre': '恐怖 / 惊悚', 'runtime': '110分钟', 'douban': '7.0', 'imdb': '6.8',
        'synopsis': '犯罪小说家发现家庭录像带，唤醒古老恶魔。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 险恶\n- 招魂',
    },
    'six-feet-under': {
        'year': '2001-2005', 'en': 'Six Feet Under', 'director': '艾伦·鲍尔',
        'country': '美国', 'genre': '剧情', 'runtime': '每集50-60分钟，共5季63集', 'douban': '9.1', 'imdb': '8.7',
        'synopsis': '费舍尔家族经营着一家殡仪馆，每一集都以一场死亡开始。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 六尺之下\n- 欲望都市',
    },
    'sixth-sense': {
        'year': '1999', 'en': 'The Sixth Sense', 'director': 'M·奈特·沙马兰 (M. Night Shyamalan)',
        'country': '美国', 'genre': '剧情 / 悬疑 / 惊悚', 'runtime': '107分钟', 'douban': '8.9', 'imdb': '8.2',
        'synopsis': '儿童心理学家马尔科姆·克罗试图帮助一个能看到死人的男孩科尔。随着治疗的深入，马尔科姆发现了关于自己的惊人真相。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 第六感\n- 分裂',
    },
    'sopranos': {
        'year': '1999-2007', 'en': 'The Sopranos', 'director': '大卫·切斯 (David Chase)',
        'country': '美国', 'genre': '剧情 / 犯罪', 'runtime': '每程43-75分钟，共6季86集', 'douban': '9.2', 'imdb': '9.2',
        'synopsis': '新泽西黑帮老大托尼·索普拉诺在事业和家庭双重压力下开始接受心理治疗。影片通过他的视角，展现了黑手党生活的日常与荒诞。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 黑道家族\n- 爱尔兰人',
    },
    'suspiria': {
        'year': '1977', 'en': 'Suspiria', 'director': '达里奥·阿基多 (Dario Argento)',
        'country': '意大利', 'genre': '恐怖', 'runtime': '98分钟', 'douban': '7.5', 'imdb': '7.3',
        'synopsis': '美国芭蕾舞学生苏西来到德国弗莱堡的一所精英舞蹈学院，却发现学校背后隐藏着女巫崇拜的黑暗秘密。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 阴风阵阵\n- 夜深血红',
    },
    'talk-to-me': {
        'year': '2022', 'en': 'Talk to Me', 'director': '丹尼·菲利普 / 迈克尔·菲利普',
        'country': '澳大利亚', 'genre': '恐怖 / 惊悚', 'runtime': '95分钟', 'douban': '6.8', 'imdb': '7.1',
        'synopsis': '一群青少年发现了一只被防腐处理的手，握住它并说"回应我"就能与死者沟通。但当米娅越过了安全时限，她释放了一个无法控制的恶灵。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 回应我\n- 遗传厄运',
    },
    'texas-chain-saw-massacre': {
        'year': '1974', 'en': 'The Texas Chain Saw Massacre', 'director': '托比·霍珀 (Tobe Hooper)',
        'country': '美国', 'genre': '恐怖', 'runtime': '83分钟', 'douban': '7.2', 'imdb': '7.4',
        'synopsis': '五个年轻人去德州乡村探望祖坟，却误入一个食人家族的地盘。电锯狂人"皮脸"开始追杀他们。',
        'platforms': [{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 德州电锯杀人狂\n- 十三号星期五',
    },
    'the-blair-witch-project': {
        'year': '1999', 'en': 'The Blair Witch Project', 'director': '丹尼尔·麦里克 / 爱德华多·桑切斯',
        'country': '美国', 'genre': '恐怖 / 悬疑', 'runtime': '81分钟', 'douban': '6.6', 'imdb': '6.5',
        'synopsis': '三名大学生进入马里兰州的森林拍摄关于布莱尔女巫的纪录片，却神秘失踪。一年后，他们的录像带被发现，记录了他们在森林中最后的恐怖经历。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 女巫布莱尔\n- 鬼影实录',
    },
    'the-conjuring': {
        'year': '2013', 'en': 'The Conjuring', 'director': '温子仁 (James Wan)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '112分钟', 'douban': '8.0', 'imdb': '7.5',
        'synopsis': '真实案件改编。超自然调查员艾德和罗琳·沃伦帮助一家七口对抗老宅中的恶灵。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 招魂\n- 安娜贝尔',
    },
    'the-descent': {
        'year': '2005', 'en': 'The Descent', 'director': '尼尔·马歇尔 (Neil Marshall)',
        'country': '英国', 'genre': '恐怖 / 惊悚 / 冒险', 'runtime': '99分钟', 'douban': '7.5', 'imdb': '7.2',
        'synopsis': '六位女性探险家深入阿巴拉契亚山脉的一个未探明洞穴系统。当出口被堵住后，她们发现自己不是唯一的居民——洞穴中生活着一种嗜血的类人生物。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 黑暗侵袭\n- 魔窟',
    },
    'the-shining': {
        'year': '1980', 'en': 'The Shining', 'director': '斯坦利·库布里克 (Stanley Kubrick)',
        'country': '美国/英国', 'genre': '恐怖 / 悬疑', 'runtime': '146分钟', 'douban': '8.3', 'imdb': '8.4',
        'synopsis': '作家杰克·托伦斯接受了看管偏远酒店远望酒店的工作，带着妻子温迪和儿子丹尼搬了进去。丹尼拥有"闪灵"能力，能看到酒店中的幽灵。杰克逐渐被酒店的邪恶力量控制，最终对家人展开追杀。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 闪灵\n- 睡梦医生',
    },
    'the-skeleton-key': {
        'year': '2005', 'en': 'The Skeleton Key', 'director': '伊恩·索夫特雷 (Iain Softley)',
        'country': '美国/德国', 'genre': '剧情 / 悬疑 / 恐怖', 'runtime': '104分钟', 'douban': '7.6', 'imdb': '6.5',
        'synopsis': '护士卡罗琳来到路易斯安那州的一座老宅照顾中风的本。她发现这所房子与胡毒巫术有关，而本的中风可能是巫术的结果。当她拿到一把万能钥匙时，她打开了阁楼中隐藏的秘密。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 万能钥匙\n- 第六感',
    },
    'the-witch-a-new-england-folktale': {
        'year': '2015', 'en': 'The Witch', 'director': '罗伯特·艾格斯 (Robert Eggers)',
        'country': '美国/加拿大', 'genre': '恐怖 / 剧情', 'runtime': '93分钟', 'douban': '7.1', 'imdb': '7.0',
        'synopsis': '17世纪新英格兰，一家被驱逐到荒野边缘独自生活。森林中的黑暗力量与家庭内部的猜忌交织。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 女巫\n- 灯塔',
    },
    'twilight-zone': {
        'year': '1959-1964', 'en': 'The Twilight Zone', 'director': '罗德·塞林 等',
        'country': '美国', 'genre': '科幻 / 奇幻 / 恐怖', 'runtime': '每集25分钟（原版）', 'douban': '9.3（原版）', 'imdb': '9.0（原版）',
        'synopsis': '每集一个独立的科幻/奇幻/恐怖故事，以出人意料的 twist ending 闻名。',
        'platforms': [{'name':'Paramount+','status':'🌐','note':'正版'}],
        'related': '- 阴阳魔界\n- 黑镜',
    },
    'us': {
        'year': '2019', 'en': 'Us', 'director': '乔丹·皮尔 (Jordan Peele)',
        'country': '美国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '116分钟', 'douban': '6.4', 'imdb': '6.8',
        'synopsis': '一家人去海边度假，却发现自己的"分身"——被称为"tethered" versions 的阴暗副本——前来追杀他们。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}],
        'related': '- 我们\n- 逃出绝命镇',
    },
    'wailing': {
        'year': '2016', 'en': 'The Wailing', 'director': '罗泓轸 (Na Hong-jin)',
        'country': '韩国', 'genre': '恐怖 / 悬疑 / 惊悚', 'runtime': '156分钟', 'douban': '7.3', 'imdb': '7.4',
        'synopsis': '韩国山村，一名警察调查一系列神秘死亡事件，发现自己的女儿也被卷入其中。',
        'platforms': [{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 哭声\n- 黄海',
    },
    'wire': {
        'year': '2002-2008', 'en': 'The Wire', 'director': '大卫·西蒙 (David Simon)',
        'country': '美国', 'genre': '剧情 / 犯罪 / 惊悚', 'runtime': '每集55-93分钟，共5季60集', 'douban': '9.3', 'imdb': '9.3',
        'synopsis': '巴尔的摩的毒品交易、警察部门、政治系统和教育体制——《火线》以全景式的视角展现了一个美国城市的系统性崩溃。',
        'platforms': [{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}],
        'related': '- 火线\n- 真探',
    },
    'x-and-pearl': {
        'year': '2022', 'en': 'X / Pearl', 'director': '缇·威斯特 (Ti West)',
        'country': '美国', 'genre': '恐怖 / 惊悚', 'runtime': 'X: 105分钟 / Pearl: 102分钟', 'douban': '6.5 / 7.3', 'imdb': '6.6 / 7.0',
        'synopsis': '《X》：1979年，一群年轻人在德州农场拍摄成人电影，却遭遇老年夫妇的追杀。《珀尔》：同一农场的年轻女主珀尔在1918年追求明星梦的故事。',
        'platforms': [{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Apple TV+','status':'🌐','note':'正版'}],
        'related': '- X / 珀尔\n- 玛克辛',
    },
}

def update_card(slug, data):
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update basic info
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
    
    # Update synopsis
    if data.get('synopsis'):
        content = re.sub(r'## 剧情简介\n\n待补充', f"## 剧情简介\n\n{data['synopsis']}", content)
    
    # Update platforms
    if data.get('platforms'):
        platform_lines = "\n".join([f"| {p['name']} | {p['status']} | {p['note']} |" for p in data['platforms']])
        content = re.sub(
            r'\| 平台 \| 状态 \| 备注 \|\n\|------\|------\|------\|\n\| 暂无信息 \| ❓ \| 待补充 \|',
            f"| 平台 | 状态 | 备注 |\n|------|------|------|\n{platform_lines}",
            content
        )
    
    # Update related
    if data.get('related'):
        content = re.sub(r'## 相关推荐\n\n- 待补充', f"## 相关推荐\n\n{data['related']}", content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True

print("Updating cards with extra data...")
updated = 0
for slug, data in EXTRA_DATA.items():
    if update_card(slug, data):
        updated += 1

print(f"Updated {updated} cards")
