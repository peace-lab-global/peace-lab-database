#!/usr/bin/env python3
"""自动生成 11-片单/README.md 索引（全量收录，幂等可重跑）。

从每张信息卡的 H1 标题提取中文名/英文名/年份，按英文名排序分组生成索引；
标题不合规的卡片会列入报告但仍以文件名收录，保证索引与目录 100% 对齐。
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FILM_DIR = os.path.join(ROOT, '11-片单')

# H1 形如：# 《中文名》 *English Name* (1968) / (2013-2015)，书名号后允许附加词（如"三部曲"）
H1 = re.compile(r'^#\s*《(?P<zh>.+?)》(?P<suffix>[^*\n]*?)\s*\*(?P<en>.+?)\*\s*[（(](?P<year>[^)）]+)[)）]')

entries = []       # (sort_key, zh, en, year, fname, kind)
malformed = []

for fn in sorted(os.listdir(FILM_DIR)):
    if not fn.endswith('.md') or fn == 'README.md':
        continue
    path = os.path.join(FILM_DIR, fn)
    with open(path, encoding='utf-8') as f:
        txt = f.read()
    first_line = txt.lstrip().split('\n', 1)[0]
    m = H1.match(first_line)
    if m:
        zh = f"《{m.group('zh').strip()}》{m.group('suffix').strip()}"
        en, year = m.group('en').strip(), m.group('year').strip()
    else:
        zh, en, year = '', fn[:-3], ''
        malformed.append(fn)
    # 类型粗分：电视剧（年份为跨度或"至今"）/ 纪录片（类型行含纪录）/ 其余按电影计
    kind = 'film'
    if re.search(r'\|\s*类型\s*\|[^|\n]*纪录', txt):
        kind = 'doc'
    elif re.search(r'\d{4}\s*[-–]\s*(\d{4})?\s*$', year) or '至今' in year:
        kind = 'tv'
    entries.append((en.lower().lstrip('《"\'*'), zh, en, year, fn, kind))

entries.sort(key=lambda e: e[0])

n_film = sum(1 for e in entries if e[5] == 'film')
n_tv = sum(1 for e in entries if e[5] == 'tv')
n_doc = sum(1 for e in entries if e[5] == 'doc')

# 按首字符分组（数字归 0-9）
groups = {}
for e in entries:
    ch = e[0][0]
    key = '0-9' if ch.isdigit() else ch.upper()
    groups.setdefault(key, []).append(e)

lines = [
    '# 电影/电视/纪录片信息卡索引',
    '',
    '> 本目录所有信息卡的完整索引，按英文原名首字母分组、中文片名排序。',
    '> 本文件由 `scripts/generate_film_list_index.py` 自动生成，请勿手工编辑。',
    '',
    '---',
    '',
    '## 📊 统计',
    '',
    f'- **总卡片数**: {len(entries)}',
    f'- **电影**: {n_film} 部',
    f'- **电视剧**: {n_tv} 部',
    f'- **纪录片**: {n_doc} 部',
    '',
    '---',
    '',
    '## 🔤 按字母顺序索引',
]

order = sorted(groups.keys(), key=lambda k: (k != '0-9', k))
for key in order:
    lines.append('')
    lines.append(f'### {key}')
    lines.append('')
    for _, zh, en, year, fn, kind in groups[key]:
        tag = {'tv': ' 📺', 'doc': ' 🎞️'}.get(kind, '')
        if zh:
            suffix_zh = zh if '》' in zh else f'《{zh}》'
            lines.append(f'- [{suffix_zh} *{en}*]({fn}) — {year}{tag}')
        else:
            lines.append(f'- [{en}]({fn}){tag}')

lines += [
    '',
    '---',
    '',
    '## 📁 子目录',
    '',
    '- [恐怖片推荐/](恐怖片推荐/) — 主题化恐怖片推荐清单',
    '- [数据/](数据/) — 片名抽取与索引生成的中间数据',
    '',
    '图例：📺 电视剧 · 🎞️ 纪录片 · 无标记为电影',
    '',
]

out = os.path.join(FILM_DIR, 'README.md')
with open(out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(f'已生成索引：{len(entries)} 张卡（电影 {n_film} / 电视剧 {n_tv} / 纪录片 {n_doc}）')
if malformed:
    print(f'\n标题不合规（已按文件名收录，建议后续修复 H1 格式）共 {len(malformed)} 张：')
    for fn in malformed:
        print(' -', fn)
sys.exit(0)
