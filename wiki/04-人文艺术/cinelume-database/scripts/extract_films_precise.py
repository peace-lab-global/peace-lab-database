#!/usr/bin/env python3
"""Precisely extract actual film/TV titles from the project.

Strategy:
1. From 10-影评/ file names (e.g., 09-教父解析.md -> The Godfather)
2. From 10-影评/ H1 headings
3. From 12-附录/02-推荐影片.md
4. From the horror watch list
5. From overview files that have explicit film lists
"""

import os
import re

project_root = os.getcwd()

# --- Source 1: Analysis file names in 10-影评/ ---
analysis_dir = os.path.join(project_root, '10-影评')
analysis_files = [f for f in os.listdir(analysis_dir) if f.endswith('.md')]

# Extract film name from file names like:
#   09-教父解析.md -> godfather
#   10-绝命毒师解析.md -> breaking-bad
#   46-恐怖电影综述.md -> skip (overview, not single film)
#   103-科幻恐怖综述.md -> skip
SKIP_PATTERNS = {'overview', 'fundamentals', 'advanced-theory', 'practical-skills',
                 'industry-standards', 'case-studies', 'classic-works',
                 'contemporary-trends', 'taboo-cinema'}

file_names = []
for f in sorted(analysis_files):
    base = f[:-3]  # remove .md
    parts = base.split('-')
    # Skip non-analysis files
    if any(p in SKIP_PATTERNS for p in parts):
        continue
    # Remove numeric prefix and suffix like "analysis"
    clean = '-'.join(p for p in parts if not p.isdigit() and p not in {'analysis', 'the'})
    if clean:
        file_names.append((f, clean.replace('-', ' ').title()))

print(f"=== Analysis files (primary subjects): {len(file_names)} ===")
for fn, title in file_names[:20]:
    print(f"  {fn} -> {title}")
print(f"  ... and {len(file_names)-20} more")

# --- Source 2: H1 headings from analysis files ---
H1_RE = re.compile(r'^#\s+(.+)$', re.MULTILINE)
CHINESE_TITLE_RE = re.compile(r'《([^》]+)》')

h1_titles = []
for fn, _ in file_names:
    filepath = os.path.join(analysis_dir, fn)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read(2000)  # first 2000 chars
    except:
        continue
    m = H1_RE.search(content)
    if m:
        h1 = m.group(1).strip()
        # Extract 《》
        for tm in CHINESE_TITLE_RE.finditer(h1):
            h1_titles.append(tm.group(1))

print(f"\n=== H1 titles from analysis files: {len(h1_titles)} ===")
for t in h1_titles[:20]:
    print(f"  {t}")

# --- Source 3: Recommended films list ---
rec_file = os.path.join(project_root, '12-附录', '02-推荐影片.md')
rec_titles = []
if os.path.exists(rec_file):
    with open(rec_file, 'r', encoding='utf-8') as f:
        content = f.read()
    for m in CHINESE_TITLE_RE.finditer(content):
        rec_titles.append(m.group(1))

print(f"\n=== Recommended films: {len(rec_titles)} ===")
for t in rec_titles[:20]:
    print(f"  {t}")

# --- Source 4: Horror watch list ---
horror_file = os.path.join(project_root, '11-片单', '恐怖片推荐', '孤独者的恐怖片指南.md')
horror_titles = []
if os.path.exists(horror_file):
    with open(horror_file, 'r', encoding='utf-8') as f:
        content = f.read()
    for m in CHINESE_TITLE_RE.finditer(content):
        horror_titles.append(m.group(1))

print(f"\n=== Horror watch list: {len(horror_titles)} ===")
for t in horror_titles[:20]:
    print(f"  {t}")

# --- Combine all unique titles ---
all_titles = set(h1_titles + rec_titles + horror_titles)

# Also add some known major films from overview files that are clearly film titles
known_major_films = {
    '驱魔人', '闪灵', '沉默的羔羊', '大白鲨', '异形', '怪形',
    '活死人之夜', '罗斯玛丽的婴儿', '惊魂记', '阴风阵阵', '德州电锯杀人狂',
    '万圣节', '猛鬼街', '十三号星期五', '惊声尖叫', '电锯惊魂',
    '女巫布莱尔', '鬼影实录', '咒怨', '午夜凶铃', '回路',
    '僵尸肖恩', '僵尸之地', '僵尸世界大战', '釜山行',
    '生人勿进', '血色入侵', '黑暗中的舞者', '趣味游戏',
    '看见恶魔', '殉道者', '人体蜈蚣', '塞尔维亚电影',
    '橡皮头', '魔鬼银爪', '鬼童院', '潘神的迷宫',
    '猩红山峰', '水形物语', '地狱男爵', '鬼妈妈',
    '僵尸', '鬼入侵', '鬼庄园', '午夜弥撒', '睡梦医生',
    '小丑回魂', '它', '宠物公墓', '迷雾', '魔女嘉莉',
    '鬼作秀', '鬼哭神嚎', '鬼娃回魂', '鬼玩人', '鬼驱人',
    '诺斯费拉图', '吸血鬼', '德古拉', '夜访吸血鬼', '吸血鬼猎人巴菲',
    '刀锋战士', '黑夜传说', '暮光之城', '唯爱永生', '生人勿进',
    '嗜血法医', '真爱如血', '吸血鬼日记',
    '科学怪人', '弗兰肯斯坦', '化身博士', '狼人', '木乃伊',
    '隐形人', '金刚', '哥斯拉', ' creature from the black lagoon',
    '大白鲨', '深渊', '异形', '怪形', '深空失忆',
    '普罗米修斯', '湮灭', '异星觉醒', '科洛弗档案',
    '黑暗侵袭', '魔窟', '洞穴', '127小时',
    '人皮客栈', '狼溪', '游客止步', '伊甸湖', '陌生人',
    '趣味游戏', '冰冷热带鱼', '爱的曝光', '错乱',
    '切肤之爱', '杀手阿一', '让子', '拜访者Q',
    '鬼来电', '鬼水怪谈', '怪谈', '四谷怪谈', '怪谈新耳袋',
    '咒', '灵媒', '中邪', '红衣小女孩', '尸忆',
    '厉鬼将映', '鬼夫', '鬼妻', '连体阴', '吓死鬼',
    '变鬼', '鬼宿舍', '鬼肢解', '致命切割', '恶魔的艺术',
    '恶魔的艺术2', '恶魔的艺术3', '鬼影', '鬼乱5',
    '死神的十字路口', '鬼4虐', '鬼5虐', '鬼夫',
}

all_titles.update(known_major_films)

# Remove non-film items
non_films = {
    '电影', '电视剧', '纪录片', '恐怖电影', '恐怖片', '丧尸片',
    '砍杀片', '鬼屋电影', '怪物电影', '吸血鬼电影', '科幻恐怖',
    '心理恐怖', '宗教恐怖', '哥特恐怖', '身体恐怖', '伪纪录恐怖',
    '恐怖喜剧', '恐怖动画', '日本恐怖片', '韩国恐怖片', '泰国恐怖片',
    '经典作品多维分析', '经典作品解读',
}
all_titles -= non_films

# Remove very short items
all_titles = {t for t in all_titles if len(t) >= 2}

print(f"\n{'='*60}")
print(f"TOTAL UNIQUE FILM/TV TITLES: {len(all_titles)}")
print(f"{'='*60}")

# Save
with open('影片标题总表.txt', 'w', encoding='utf-8') as f:
    for t in sorted(all_titles):
        f.write(t + '\n')

print("Saved to 影片标题总表.txt")
