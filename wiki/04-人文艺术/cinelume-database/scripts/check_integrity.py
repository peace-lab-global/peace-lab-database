#!/usr/bin/env python3
"""仓库完整性检查（供 CI 与本地使用）。

检查项：
  1. 断链：md 内链指向的相对路径文件必须存在（含 #待创建 标注的仍计为警告）
  2. macOS 副本工件：文件名含 " 2.md" / " copy" 
  3. 非法文件名字符（项目规范：中英文命名，禁止空格与 :*?"<>| 等特殊字符）
  4. 占位符话术残留（"- 同类型推荐" 裸行 / "保持专注，不要错过关键情节转折"）
  5. 未核实平台断言（"✅ 国内正版可观看" 图例表）

退出码：发现 error 时为 1（CI 失败），仅 warning 时为 0。
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)

SKIP_DIRS = {'.git', '.qoder', '.claude', 'scripts', 'node_modules'}
# 元文档会引用特征话术作为示例，豁免内容类检查
META_FILES = {'全库评估.md', '项目评估.md', '内容评估.md', 'CHANGELOG.md'}
LINK = re.compile(r'\]\(([^)#\s]+\.md)\)')

errors, warnings = [], []

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
    for fn in files:
        p = os.path.normpath(os.path.join(root, fn))
        # 2/3: 文件名检查
        if fn.endswith('.md') or fn.endswith('.py'):
            if ' 2.' in fn or ' copy' in fn.lower():
                errors.append(f'[副本工件] {p}')
            if re.search(r'[\s/:*?"<>|]', fn):
                errors.append(f'[非法文件名字符] {p}')
        if not fn.endswith('.md') or fn in META_FILES:
            continue
        txt = open(p, encoding='utf-8').read()
        # 1: 断链
        for m in LINK.finditer(txt):
            target = os.path.normpath(os.path.join(os.path.dirname(p), m.group(1)))
            if not os.path.exists(target):
                line_txt = txt[:m.start()].count('\n') + 1
                msg = f'[断链] {p}:{line_txt} -> {m.group(1)}'
                if '待创建' in txt[max(0, m.start() - 200):m.end() + 200]:
                    warnings.append(msg + '（已标注待创建）')
                else:
                    errors.append(msg)
        # 4: 占位符
        if re.search(r'^- 同类型推荐\s*$', txt, re.M):
            errors.append(f'[占位推荐] {p}')
        if '保持专注，不要错过关键情节转折' in txt:
            errors.append(f'[模板句] {p}')
        # 5: 平台断言
        if '✅ 国内正版可观看' in txt:
            errors.append(f'[未核实平台表] {p}')

for w in warnings:
    print('WARN ', w)
for e in errors:
    print('ERROR', e)
print(f'\n共 {len(errors)} 个错误，{len(warnings)} 个警告')
sys.exit(1 if errors else 0)
