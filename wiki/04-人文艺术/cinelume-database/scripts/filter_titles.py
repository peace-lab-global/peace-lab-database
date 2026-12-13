#!/usr/bin/env python3
"""Filter extracted titles to keep only actual film/TV/documentary titles."""

with open('标题提取报告.md', 'r') as f:
    lines = f.readlines()

in_all_titles = False
titles = []
for line in lines:
    if '## All Unique Titles' in line:
        in_all_titles = True
        continue
    if in_all_titles and line.startswith('- 《'):
        title = line[3:-2].strip()
        titles.append(title)

print(f"Total extracted: {len(titles)}")

# Simple exclusion: if title contains these keywords, it's likely not a film
exclude_keywords = [
    '访谈', '分析', '专题', '研究', '理论', '美学', '产业',
    '手册', '指南', '导论', '概论', '基础', '完全手册', '入门',
    '技巧', '语法', '实践', '法则', '规则', '自我修养', '生存指南',
    '札记', '笔记', '日记', '全书', '官方', '剧本集',
    '复兴', '崛起', '衰落', '转型', '超越', '谱系', '对话', '跨界',
    '视角', '伦理', '政治学', '神学', '心理学', '社会学', '文化学',
    '符号学', '新方法', '新浪潮', '银幕改编', '改编',
    '文化', '传统', '目录', '前言', '后记', '附录', '术语表',
    '参考书目', '推荐阅读', '核心概念', '基本原则', '理论框架',
    '案例研究', '历史回顾', '当代趋势', '未来展望', '方法论',
    '操作手册', '第一部分', '第二部分', '第一章', '第二章',
    '第一节', '第二节', '总结', '引言', '正文', '结论', '讨论',
    '注释', '参考文献', '学习路径', '影评', '批评', '已死',
    '数字时代', '数字人文', '跨文化', '电影研究', '流媒体时代',
    '后9/11', '千禧一代', '青少年文化', '育儿焦虑', '童年创伤',
    '战争创伤', '种族与恐怖', '种族主义', '性别与凝视', '女性主义',
    '母职', '父职', '老年欲望', '同性恋', '酷儿', '残疾研究',
    '素食主义', '药物与电影', '食物与电影', '佛教因果观',
    '北欧民俗', '韩国萨满教', '日本鬼屋', '水与日常', '怪谈与歌舞伎',
    '清教徒美国', '缅因州的黑暗', '斯蒂芬·金的德里宇宙',
    '科学怪人的科学伦理', '弗兰肯斯坦的科学伦理', '布拉姆·斯托克',
    '德古拉神话', '吸血鬼与基督教', '吸血鬼作为', '吸血鬼的性',
    '僵尸的文化史', '消费社会', '丧尸隐喻', '传染病',
    '1980年代怀旧', '玩具营销', '艾滋病危机', '后人类主义',
    '德勒兹', '拟像与仿真', '现象学', '空间诗学', '建筑与恐怖',
    '家庭空间的背叛', '精神分析与建筑', '郊区恐怖', '空间政治',
    '内陆恐怖', '景观作为威胁', '底特律废墟', '底特律郊区',
    '手持摄影', '停格动画', '定格动画', '8mm恐怖', '16mm恐怖',
    '黑白电影', '合成器恐怖', '合成器复兴', '模拟合成器',
    '电子声音', '数字声音', '声音恐怖', '恐怖声音',
    '伯纳德·赫尔曼', '霍华德·肖', '约翰·威廉姆斯',
    'Disasterpeace', '科林·斯泰森', '凯特·布什复兴',
    '音乐作为叙事', '女武神骑行', '在山魔王的宫殿里',
    '为弦乐所作', 'roguelike', '游戏改编',
    '真实事件改编', '基于真实事件', '伦理与营销',
    '伪纪录恐怖伦理', '真实犯罪伦理', '创作者与作品',
    '审查与抵抗', '邪教与美国', '邪教电影', '宗教虐待',
    '信仰的悬崖', '群体心理学', '乌合之众', '大众心理学',
    '观看伦理', '解释开放性', '认知挑战', '认知恐怖',
    '无动机恐怖', '存在主义视角', '悲伤与恐怖', '悲伤与电影',
    '悲伤作为恐怖', '心理维度', '静默作为恐怖语言',
    '技术恐惧', '从午夜凶铃到黑镜', '从索多玛到钛',
    '欧洲身体恐怖', '从鲁滨逊到汉尼拔', '食人作为隐喻',
    '从哥特到现代恐怖', '是鬼还是疯狂', '从闪灵到潜伏',
    '父亲作为威胁', '家庭悲剧', '家庭入侵', '入侵恐怖',
    '螺丝在拧紧', '无辜的人', '失落的感怀', '过去的感怀',
    '斯蒂芬·金改编', '金改编恐怖片', '斯蒂芬·金与儿童恐怖',
    '科波拉的德古拉', '视觉奢华', '弗兰肯斯坦新娘',
    '续集的超越', '弗兰肯斯坦大战狼人', '怪医', 'jekyll', 'hyde',
    '化身博士',
]

# Exclude if starts with these (article titles)
exclude_starts = [
    '电影', '导演', '剪辑', '摄影', '声音', '表演', '美术',
    '编剧', '制片', '类型', '风格', '流派', '恐怖电影', '恐怖片',
    '丧尸片', '砍杀片', '鬼屋电影', '怪物电影', '吸血鬼电影',
    '科幻恐怖', '心理恐怖', '宗教恐怖', '哥特恐怖', '身体恐怖',
    '伪纪录恐怖', '恐怖喜剧', '恐怖动画', '日本恐怖片',
    '韩国恐怖片', '泰国恐怖片', '东南亚恐怖片', '澳大利亚恐怖片',
    '新西兰恐怖片', '加拿大恐怖片', '墨西哥恐怖片', '欧洲极端恐怖',
    '新法国极端主义', '美国独立恐怖片史', '低成本恐怖片',
    '经典作品', '案例分析', '基础知识', '实践技巧', '进阶理论',
    '当代发展', '学习路径', '术语表', '参考书目', '推荐阅读',
    '影评', '好莱坞', '欧洲电影的某种倾向', '新浪潮', '新现实主义',
    '德国表现主义', '吸引力电影', '电影1', '电影2', '电影书写',
    '雕刻时光', '可见的人', '电影感', '电影感觉', '电影形式',
    '想象的能指', '视觉快感', '看的伦理', '看电影的艺术',
    '电影审查', '电影法律', '新媒体', '元电影', '不可靠叙述',
    '对白的解剖', '叙事诡计', '类型融合', '电影语言的语法',
    '电影/类型', '电影新作', '后期特效', '数字电影', '数字人文',
    '电影产业', '电影制片人', '制片管理', '电影体验', '电影作为',
    '电影是什么', '电影的本性', '电影的意义', '电影的秘密',
    '电影的视觉', '电影类型', '电影诗学', '电影手册', '电影理论',
    '电影理论基', '电影理论：', '后理论', '电影批评', '电影批评面',
    '如何写影评', '电影分析', '视听', '影像暴力', '场面调度',
    '表演的边界', '屏幕表演', 'On Acting', 'Respect for Acting',
    'True and False', 'The Intent', 'The Actor', 'The Power',
    'The Mastery', 'Psychophysical', 'The Art of Acting',
    'Production Design', 'The Art of Production', 'The Art of Color',
    'The Art of VFX', 'The VES', 'Masters of FX',
    'Digital Compositing', 'Film Production', 'Producing for TV',
    'The Producer', 'The Complete Film', 'The Movie Business',
    'Mix Magazine', 'Sound on Sound', 'Cinefex', 'Scriptnotes',
    'Directing Actors', 'Better Call Saul Insider',
    'Saul Goodman Legal', 'Lost Podcast', 'Room to Dream',
    'Lynch on Lynch', 'Fire Cannot Kill', 'Inside HBO',
    'The Crown', 'The World of', 'The Real Life', 'The Real Mad Men',
    'Mad Men Carousel', 'Mad Men and Philosophy',
    'The Sopranos Sessions', 'The Sopranos and Philosophy',
    'True Detective and Philosophy', 'Black Mirror and Philosophy',
    'Westworld and Philosophy', 'Arrested Development and Philosophy',
    'Seinfeld and Philosophy', 'The Simpsons and Philosophy',
    'The X-Files and Philosophy', 'Reading Six Feet',
    'Tapping into The Wire', 'Finding Lost', 'Lost Humanity',
    'The Netflix Effect', 'Deny All Knowledge', 'Difficult Men',
    'The Revolution Was Televised', 'The Sitcom', 'Satire TV',
    'Planet Simpson', 'Springfield Confidential', 'Villanelle',
    'Generation Friends', 'Friends: The Reunion',
    'Fleabag: The Scriptures', 'Succession: The Official',
    'This Is Us', 'The League of Gentlemen',
    'Peaky Blinders: The Real Story', 'The Writer\'s Tale',
    'Sherlock: The Casebook', 'Inside Black Mirror',
    'Crystal Lake Memories', 'Hearts of Darkness', 'Final Cut',
    'Easy Riders, Raging Bulls', 'Rebel Without a Crew',
    'If Chins Could Kill', 'The Problem with Apu',
    'All the Pieces Matter', 'The Big Picture',
    'Art and Visual Perception', 'Animation in the Home',
    'Drawn to Television', 'Audio-Vision', 'Impro: Improvisation',
]

filtered = []
for t in titles:
    skip = False
    # Check exact match in exclude_keywords
    for kw in exclude_keywords:
        if kw in t:
            skip = True
            break
    if skip:
        continue
    # Check starts with
    for sw in exclude_starts:
        if t.startswith(sw):
            skip = True
            break
    if skip:
        continue
    # Skip single words that are generic
    if len(t) <= 2:
        continue
    # Skip if it's just a number or pattern like "1.19:1"
    if t.replace('.', '').replace(':', '').replace('/', '').replace('-', '').isdigit():
        continue
    filtered.append(t)

print(f"After filtering: {len(filtered)}")
print("\nFirst 50 filtered titles:")
for t in filtered[:50]:
    print(f"  {t}")

# Save to file
with open('过滤标题.txt', 'w', encoding='utf-8') as f:
    for t in sorted(filtered):
        f.write(t + '\n')
print(f"\nSaved to 过滤标题.txt")
