#!/usr/bin/env python3
"""幂等修复：将信息卡中未经核实的平台可用性表替换为保守查询指引。

用法：
    python3 scripts/fix_watch_availability.py --dry-run   # 只报告
    python3 scripts/fix_watch_availability.py             # 执行替换
"""
import os
import re
import sys

os.chdir(os.path.join(os.path.dirname(__file__), '..'))

CONSERVATIVE = (
    '## 观看地址\n\n'
    '> 建议在 [豆瓣电影](https://movie.douban.com) 或 JustWatch 查询'
    '当前可用的正版平台，availability 随时间变动。\n'
)

# 命中特征：观看地址区段内含平台状态表或图例符号
SUSPECT = re.compile(r'\|\s*平台\s*\||✅|⚠️|🌐 海外流媒体')
SECTION = re.compile(r'## 观看地址\n.*?(?=\n## |\Z)', re.DOTALL)

dry = '--dry-run' in sys.argv
changed = []
for root, dirs, files in os.walk('11-片单'):
    dirs[:] = [d for d in dirs if d not in ('data',)]
    for fn in files:
        if not fn.endswith('.md') or fn == 'README.md':
            continue
        p = os.path.join(root, fn)
        txt = open(p, encoding='utf-8').read()
        m = SECTION.search(txt)
        if not m or not SUSPECT.search(m.group(0)):
            continue
        new = SECTION.sub(CONSERVATIVE, txt, count=1)
        if new != txt:
            changed.append(p)
            if not dry:
                open(p, 'w', encoding='utf-8').write(new)

print(('WOULD CHANGE' if dry else 'CHANGED') + ':', len(changed))
for c in changed:
    print(' -', c)
