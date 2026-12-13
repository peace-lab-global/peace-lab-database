#!/usr/bin/env python3
import os, re
OUTPUT_DIR = 'film-cards'

DB = {
    'twin-peaks': {'cn':'双峰','en':'Twin Peaks','year':'1990-1991','director':'大卫·林奇、马克·弗罗斯特','country':'美国','genre':'悬疑 / 剧情 / 恐怖','runtime':'每集45-94分钟，共2季30集+电影','douban':'9.0','imdb':'8.8','synopsis':'FBI探员戴尔·库珀来到双峰镇调查少女劳拉·帕尔默的谋杀案，却发现这个看似宁静的小镇隐藏着黑暗的秘密。','theme_analysis':'大卫·林奇将肥皂剧、黑色电影与超现实主义融合，创造了电视史上最独特的作品。','viewing_guide':'### 最佳环境\n深夜观看。注意林奇标志性的"红房间"场景。','platforms':[{'name':'Paramount+','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}]},
    'lost': {'cn':'迷失','en':'Lost','year':'2004-2010','director':'J·J·艾布拉姆斯等','country':'美国','genre':'科幻 / 悬疑','runtime':'每集42-88分钟，共6季121集','douban':'8.6','imdb':'8.3','synopsis':'Oceanic 815航班坠毁在神秘岛屿，幸存者们发现岛屿有超自然力量。','theme_analysis':'21世纪最具影响力的电视剧之一，探讨命运、信仰与救赎。','viewing_guide':'### 最佳环境\n长假 binge-watch。注意每集开头的"眼"特写。','platforms':[{'name':'Disney+','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'succession': {'cn':'继承之战','en':'Succession','year':'2018-2023','director':'杰西·阿姆斯特朗','country':'美国','genre':'剧情','runtime':'每集56-90分钟，共4季39集','douban':'9.3','imdb':'8.9','synopsis':'传媒大亨罗伊家族争夺企业控制权。','theme_analysis':'莎士比亚式家族悲剧的现代版，结局完美。','viewing_guide':'### 最佳环境\n专注观看，对话密集。主题曲由Nicholas Britell创作。','platforms':[{'name':'HBO Max','status':'🌐','note':'正版'}]},
    'seinfeld': {'cn':'宋飞正传','en':'Seinfeld','year':'1989-1998','director':'拉里·大卫、杰瑞·宋飞','country':'美国','genre':'喜剧','runtime':'每集22-26分钟，共9季180集','douban':'9.4','imdb':'8.9','synopsis':'一部关于"什么都没有"的剧，四个纽约朋友的日常琐事。','theme_analysis':'重新定义情景喜剧，"自私角色"模式的鼻祖。','viewing_guide':'### 最佳环境\n任何时间。注意每集多个plot line在结尾的巧妙交织。','platforms':[{'name':'Netflix','status':'🌐','note':'全球正版'}]},
    'office-us': {'cn':'办公室 (美版)','en':'The Office (US)','year':'2005-2013','director':'格雷格·丹尼尔斯','country':'美国','genre':'喜剧','runtime':'每集22-42分钟，共9季201集','douban':'9.3','imdb':'9.0','synopsis':'斯克兰顿纸业分公司的伪纪录片日常。','theme_analysis':'伪纪录片巅峰，探讨工作场所的孤独。','viewing_guide':'### 最佳环境\n坚持过第一季，渐入佳境。注意"反应镜头"。','platforms':[{'name':'Peacock','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}]},
    'x-files': {'cn':'X档案','en':'The X-Files','year':'1993-2018','director':'克里斯·卡特','country':'美国','genre':'科幻 / 悬疑 / 恐怖','runtime':'每集44-45分钟，共11季218集','douban':'8.7','imdb':'8.6','synopsis':'FBI探员穆德和斯嘉丽调查超自然现象。','theme_analysis':'1990年代流行文化标志，"真相就在那里"。','viewing_guide':'### 最佳环境\n深夜看"怪物-of-the-week"。注意科学与直觉的对话。','platforms':[{'name':'Disney+','status':'🌐','note':'正版'},{'name':'Hulu','status':'🌐','note':'正版'}]},
    'inside-no9': {'cn':'9号秘事','en':'Inside No. 9','year':'2014-','director':'里斯·谢尔史密斯、史蒂夫·佩姆伯顿','country':'英国','genre':'喜剧 / 悬疑 / 恐怖','runtime':'每集30分钟','douban':'9.1','imdb':'8.6','synopsis':'每集独立故事，发生在与9相关的地点，总有反转。','theme_analysis':'英国电视当代杰作，极简场景中的叙事无限可能。','viewing_guide':'### 最佳环境\n binge-watch。推荐S1E1、S2E2、S3E3。','platforms':[{'name':'BBC iPlayer','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分季'}]},
    'peaky-blinders': {'cn':'浴血黑帮','en':'Peaky Blinders','year':'2013-2022','director':'史蒂文·奈特','country':'英国','genre':'犯罪 / 剧情','runtime':'每集55-82分钟，共6季36集','douban':'9.1','imdb':'8.8','synopsis':'一战后伯明翰Shelby家族的犯罪帝国。','theme_analysis':'英国时代剧经典，西里安·墨菲塑造最迷人反英雄。','viewing_guide':'### 最佳环境\n开启音响，配乐是灵魂。注意服装和发型变化。','platforms':[{'name':'Netflix','status':'🌐','note':'全球正版'},{'name':'BBC iPlayer','status':'🌐','note':'正版'}]},
    'crown': {'cn':'王冠','en':'The Crown','year':'2016-2023','director':'彼得·摩根','country':'英国','genre':'剧情 / 历史','runtime':'每集47-61分钟，共6季60集','douban':'9.3','imdb':'8.6','synopsis':'英国女王伊丽莎白二世的统治生涯。','theme_analysis':'关于责任、牺牲与个人欲望的深刻作品。','viewing_guide':'### 最佳环境\n安静夜晚观看。注意每批演员的不同气质。','platforms':[{'name':'Netflix','status':'🌐','note':'全球正版'}]},
    'doctor-who': {'cn':'神秘博士','en':'Doctor Who','year':'1963-1989, 2005-','director':'多位','country':'英国','genre':'科幻 / 冒险','runtime':'每集25-90分钟','douban':'8.9','imdb':'8.6','synopsis':'外星人时间领主"博士"乘坐TARDIS拯救宇宙。','theme_analysis':'史上最长寿科幻剧，善良和好奇心是最强武器。','viewing_guide':'### 最佳环境\n从2005新版开始。推荐第9任或第11任博士入门。','platforms':[{'name':'BBC iPlayer','status':'🌐','note':'正版'},{'name':'Disney+','status':'🌐','note':'部分季'}]},
    'dark': {'cn':'暗黑','en':'Dark','year':'2017-2020','director':'巴伦·博·达尔等','country':'德国','genre':'科幻 / 悬疑','runtime':'每集45-73分钟，共3季26集','douban':'9.0','imdb':'8.7','synopsis':'德国小镇温登的少年失踪案，揭开跨越三代的时间旅行秘密。','theme_analysis':'Netflix最烧脑原创剧，时间旅行与存在主义哲学。','viewing_guide':'### 最佳环境\n完全清醒，准备家庭关系图。所有答案在第三季。','platforms':[{'name':'Netflix','status':'🌐','note':'全球正版'}]},
    'killing-eve': {'cn':'杀死伊芙','en':'Killing Eve','year':'2018-2022','director':'菲比·沃勒-布里奇等','country':'英国/美国','genre':'惊悚 / 喜剧','runtime':'每集42分钟，共4季32集','douban':'8.8','imdb':'8.1','synopsis':'情报人员伊芙追踪女杀手薇拉内尔，界限模糊。','theme_analysis':'重新定义猫鼠游戏，朱迪·科默惊艳表演。','viewing_guide':'### 最佳环境\n binge-watch。注意薇拉内尔的服装设计。','platforms':[{'name':'BBC iPlayer','status':'🌐','note':'正版'},{'name':'Hulu','status':'🌐','note':'正版'}]},
    'chernobyl': {'cn':'切尔诺贝利','en':'Chernobyl','year':'2019','director':'约翰·伦克','country':'美国/英国','genre':'剧情 / 历史','runtime':'每集60-72分钟，共5集','douban':'9.6','imdb':'9.3','synopsis':'1986年切尔诺贝利核事故的 dramatization。','theme_analysis':'关于谎言、真相与集体牺牲的寓言。','viewing_guide':'### 最佳环境\n白天观看，氛围压抑。第3、4集尤其令人心碎。','platforms':[{'name':'HBO Max','status':'🌐','note':'正版'}]},
    'jaws': {'cn':'大白鲨','en':'Jaws','year':'1975','director':'史蒂文·斯皮尔伯格','country':'美国','genre':'惊悚 / 冒险','runtime':'124分钟','douban':'7.8','imdb':'8.1','synopsis':'艾米蒂岛被大白鲨威胁，警长布罗迪等人联手追捕。','theme_analysis':'暑期大片诞生之作，"less is more"恐怖法则。','viewing_guide':'### 最佳环境\n夏天观看，然后不敢游泳。注意两音符配乐。','platforms':[{'name':'腾讯视频','status':'✅','note':'有正版'},{'name':'爱奇艺','status':'✅','note':'有正版'},{'name':'优酷','status':'✅','note':'有正版'}]},
    'nosferatu': {'cn':'诺斯费拉图','en':'Nosferatu','year':'1922','director':'F·W·茂瑙','country':'德国','genre':'恐怖 / 奇幻','runtime':'94分钟','douban':'8.4','imdb':'7.9','synopsis':'房地产经纪人发现客户奥洛克伯爵是吸血鬼。','theme_analysis':'德国表现主义巅峰，吸血鬼电影鼻祖。','viewing_guide':'### 最佳环境\n有现场钢琴配乐的版本。注意奥洛克上楼梯的影子。','platforms':[{'name':'YouTube','status':'🌐','note':'公共领域免费'},{'name':'Criterion Channel','status':'🌐','note':'正版修复版'}]},
    'childs-play': {'cn':'鬼娃回魂','en':'Child\'s Play','year':'1988','director':'汤姆·霍兰德','country':'美国','genre':'恐怖 / 惊悚','runtime':'87分钟','douban':'6.9','imdb':'6.7','synopsis':'杀人犯灵魂附身"好孩子"娃娃恰奇。','theme_analysis':'杀手玩偶类型开创者，童年纯真变为恐怖载体。','viewing_guide':'### 最佳环境\n白天观看。注意布拉德·道里夫的配音。','platforms':[{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'devils-rejects': {'cn':'千尸屋','en':'The Devil\'s Rejects','year':'2005','director':'罗布·赞比','country':'美国','genre':'恐怖 / 犯罪','runtime':'107分钟','douban':'6.8','imdb':'6.8','synopsis':'变态杀人家庭Firefly家族逃亡，警长誓言追捕。','theme_analysis':'1970年代剥削电影致敬，结尾"Free Bird"蒙太奇经典。','viewing_guide':'### 最佳环境\n不要在饭前观看。极其粗俗暴力。','platforms':[{'name':'Shudder','status':'🌐','note':'正版'},{'name':'Tubi','status':'🌐','note':'免费观看'}]},
    'sinister': {'cn':'险恶','en':'Sinister','year':'2012','director':'斯科特·德瑞克森','country':'美国/英国','genre':'恐怖 / 惊悚','runtime':'110分钟','douban':'7.0','imdb':'6.8','synopsis':'犯罪小说家发现家庭录像带，唤醒古老恶魔。','theme_analysis':'2010年代最具氛围恐怖片之一，"家庭录像"形式令人不安。','viewing_guide':'### 最佳环境\n深夜独自观看。注意家庭录像带的画面。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'it-follows': {'cn':'它在身后','en':'It Follows','year':'2014','director':'大卫·罗伯特·米切尔','country':'美国','genre':'恐怖 / 悬疑','runtime':'100分钟','douban':'6.4','imdb':'6.8','synopsis':'少女杰伊被诅咒，一个缓慢但不可阻挡的存在会永远跟随她。','theme_analysis':'当代恐怖片中最独特的概念之一。将性传播疾病隐喻化为超自然追杀，创造了无尽的焦虑感。','viewing_guide':'### 最佳环境\n suburban 环境中观看，因为影片的恐怖来自日常空间。注意复古的合成器配乐。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'invisible-man': {'cn':'隐形人','en':'The Invisible Man','year':'2020','director':'雷·沃纳尔','country':'美国/澳大利亚','genre':'恐怖 / 科幻 / 惊悚','runtime':'124分钟','douban':'7.1','imdb':'7.1','synopsis':'塞西莉亚从虐待关系中逃脱，但前男友自杀后，她开始被一个看不见的存在跟踪。','theme_analysis':'将经典怪物故事转化为#MeToo时代的家庭暴力寓言。摄影机经常在空无一人的地方停留——这是全片最恐怖的地方。','viewing_guide':'### 最佳环境\n建议独自观看，因为影片关于"被看不见的威胁监视"的焦虑感极为强烈。','platforms':[{'name':'腾讯视频','status':'⚠️','note':'曾有正版'},{'name':'爱奇艺','status':'⚠️','note':'曾有正版'},{'name':'HBO Max','status':'🌐','note':'正版'}]},
    'x-and-pearl': {'cn':'X / 珀尔','en':'X / Pearl','year':'2022','director':'缇·威斯特','country':'美国','genre':'恐怖 / 惊悚','runtime':'X: 105分钟 / Pearl: 102分钟','douban':'6.5 / 7.3','imdb':'6.6 / 7.0','synopsis':'《X》：1979年，一群年轻人在德州农场拍摄成人电影，却遭遇老年夫妇的追杀。《珀尔》：同一农场的年轻女主珀尔在1918年追求明星梦的故事。','theme_analysis':'缇·威斯特对剥削电影的元评论。米娅·高斯在两部片中的表演令人惊艳——她既是受害者也是怪物。','viewing_guide':'### 最佳环境\n先看《珀尔》再看《X》，最后看《玛克辛》(2024)。这是一个完整的三部曲。','platforms':[{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Apple TV+','status':'🌐','note':'正版'}]},
    'wailing': {'cn':'哭声','en':'The Wailing','year':'2016','director':'罗泓轸','country':'韩国','genre':'恐怖 / 悬疑 / 惊悚','runtime':'156分钟','douban':'7.3','imdb':'7.4','synopsis':'韩国山村，一名警察调查一系列神秘死亡事件，发现自己的女儿也被卷入其中。','theme_analysis':'韩国恐怖片的当代杰作。罗泓轸将萨满教、基督教和民间信仰交织，创造了一个令人困惑但极其有力的恐怖世界。','viewing_guide':'### 最佳环境\n建议在不受打扰的状态下观看，因为影片长达156分钟且信息密集。结局需要反复思考。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'conjuring': {'cn':'招魂','en':'The Conjuring','year':'2013','director':'温子仁 (James Wan)','country':'美国','genre':'恐怖 / 悬疑 / 惊悚','runtime':'112分钟','douban':'8.0','imdb':'7.5','synopsis':'真实案件改编。超自然调查员艾德和罗琳·沃伦帮助一家七口对抗老宅中的恶灵。','theme_analysis':'温子仁招魂宇宙的开山之作。它复兴了经典鬼屋恐怖片，用精湛的摄影和音效设计证明了传统恐怖手法依然有效。','viewing_guide':'### 最佳环境\n深夜、关灯、戴耳机。温子仁的 Jump Scare 虽然老套但执行得极为精准。','platforms':[{'name':'HBO Max','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'腾讯视频','status':'⚠️','note':'用户上传'}]},
    'witch': {'cn':'女巫','en':'The Witch','year':'2015','director':'罗伯特·艾格斯','country':'美国/加拿大','genre':'恐怖 / 剧情','runtime':'93分钟','douban':'7.1','imdb':'7.0','synopsis':'17世纪新英格兰，一家被驱逐到荒野边缘独自生活。森林中的黑暗力量与家庭内部的猜忌交织。','theme_analysis':'清教徒家庭的黑森林寓言。使用古英语对白，自然环境的压迫感——森林、黑暗、野生动物都是恐怖元素。','viewing_guide':'### 最佳环境\n使用耳机，因为自然环境的音效是恐惧的重要组成部分。注意古英语对白需要适应。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'midsommar': {'cn':'仲夏夜惊魂','en':'Midsommar','year':'2019','director':'阿里·艾斯特','country':'美国/瑞典','genre':'恐怖 / 剧情 / 悬疑','runtime':'148分钟','douban':'7.1','imdb':'7.1','synopsis':'丹妮在家人自杀后随男友去瑞典参加仲夏节，却发现这个看似和平的公社隐藏着可怕的仪式。','theme_analysis':'阿里·艾斯特将悲痛、分手与异教仪式编织在一起。影片的恐怖来自明亮的阳光——最可怕的事情发生在白昼之下。','viewing_guide':'### 最佳环境\n务必在白天观看（讽刺地）。影片极度明亮，但内容极其黑暗。导演剪辑版比剧场版更加完整。','platforms':[{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}]},
    'hannibal': {'cn':'汉尼拔','en':'Hannibal','year':'2013-2015','director':'布莱恩·富勒','country':'美国','genre':'犯罪 / 剧情 / 惊悚','runtime':'每集44分钟，共3季39集','douban':'8.7','imdb':'8.5','synopsis':'FBI探员威尔·格雷厄姆与精神科医生汉尼拔·莱克特之间的关系，从合作到对峙。','theme_analysis':'电视史上最华丽的犯罪剧。布莱恩·富勒将恐怖提升到了艺术的高度——每一集都是一场视觉盛宴，食人场景被拍得如同高级料理节目。','viewing_guide':'### 最佳环境\n建议在大屏幕上观看，因为摄影和美术设计是顶级的。不要在吃饭时观看。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'mist': {'cn':'迷雾','en':'The Mist','year':'2007','director':'弗兰克·德拉邦特','country':'美国','genre':'恐怖 / 科幻 / 惊悚','runtime':'126分钟','douban':'8.0','imdb':'7.1','synopsis':'小镇被神秘的迷雾笼罩，雾中隐藏着可怕的生物。一群被困在超市中的人必须面对外部威胁和内部的恐慌。','theme_analysis':'斯蒂芬·金改编中最被低估的作品之一。影片探讨了极端环境下人性的脆弱，以及宗教狂热如何在恐惧中滋生。结局是影史上最令人心碎的之一。','viewing_guide':'### 最佳环境\n阴天或雨天观看效果更佳。注意黑白版的《迷雾》——德拉邦特原本就是希望拍成黑白片。','platforms':[{'name':'Netflix','status':'🌐','note':'部分地区'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'frankenstein': {'cn':'弗兰肯斯坦','en':'Frankenstein','year':'1931','director':'詹姆斯·惠尔','country':'美国','genre':'恐怖 / 科幻','runtime':'70分钟','douban':'7.9','imdb':'7.8','synopsis':'科学家亨利·弗兰肯斯坦用尸体拼凑创造生命，但他的造物——一个被误解的怪物——成为了社会的弃儿。','theme_analysis':'环球怪物电影的巅峰。波利斯·卡洛夫饰演的怪物不需要台词就能让观众流泪——他是影史最可怜的"怪物"。','viewing_guide':'### 最佳环境\n建议观看修复版。注意卡洛夫的表演——他用眼神和身体语言传达了无尽的悲伤。','platforms':[{'name':'YouTube','status':'🌐','note':'用户上传'},{'name':'Amazon Prime','status':'🌐','note':'正版'}]},
    'carrie': {'cn':'魔女嘉莉','en':'Carrie','year':'1976','director':'布莱恩·德·帕尔玛','country':'美国','genre':'恐怖 / 剧情','runtime':'98分钟','douban':'7.5','imdb':'7.4','synopsis':'内向女高中生嘉莉拥有心灵感应能力，在毕业舞会上愤怒爆发。','theme_analysis':'斯蒂芬·金第一部改编小说，校园恐怖片鼻祖。舞会场景是影史最经典复仇时刻。','viewing_guide':'### 最佳环境\n情绪平稳时观看。注意帕尔玛分屏技术和结尾"手"。','platforms':[{'name':'Amazon Prime','status':'🌐','note':'正版'},{'name':'Netflix','status':'🌐','note':'部分地区'}]},
}

def update_card(slug, data):
    filepath = os.path.join(OUTPUT_DIR, f"{slug}.md")
    if not os.path.exists(filepath):
        print(f"  Skip: {slug}")
        return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    cn = data.get('cn',''); en = data.get('en',''); year = data.get('year','')
    director = data.get('director',''); country = data.get('country',''); genre = data.get('genre','')
    runtime = data.get('runtime',''); douban = data.get('douban',''); imdb = data.get('imdb','')
    synopsis = data.get('synopsis',''); theme = data.get('theme_analysis',''); guide = data.get('viewing_guide','')
    platforms = data.get('platforms',[])
    platform_lines = [f"| {p['name']} | {p['status']} | {p['note']} |" for p in platforms]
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
        content = re.sub(r'\| 平台 \| 状态 \| 备注 \|\n\|[^\n]*\|\n\|[^\n]*\|', f'| 平台 | 状态 | 备注 |\n|------|------|------|\n{platform_table}', content)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  Updated: {filepath}")

if __name__ == '__main__':
    print(f"Updating {len(DB)} film cards (Batch 3)...")
    for slug, data in DB.items():
        update_card(slug, data)
    print("Done!")
