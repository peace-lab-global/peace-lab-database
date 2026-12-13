#!/usr/bin/env python3
"""白宫风云 专题最终验证：链接完整性 + 统计"""
import os, re, sys
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent.parent / "14-专题" / "白宫风云")
link_re = re.compile(r'\]\(([^)#\s]+\.md)(#[^)]*)?\)')

total_links = 0
broken = []
files = 0
for dirpath, _, filenames in os.walk(ROOT):
    for fn in sorted(filenames):
        if not fn.endswith(".md"):
            continue
        files += 1
        fp = os.path.join(dirpath, fn)
        with open(fp, encoding="utf-8") as f:
            text = f.read()
        for m in link_re.finditer(text):
            target = m.group(1)
            if target.startswith("http"):
                continue
            total_links += 1
            resolved = os.path.normpath(os.path.join(dirpath, target))
            if not os.path.isfile(resolved):
                broken.append(f"{os.path.relpath(fp, ROOT)} -> {target}")

print(f"扫描 md 文件数: {files}")
print(f"相对 md 链接总数: {total_links}")
print(f"断链数: {len(broken)}")
for b in broken:
    print("  BROKEN:", b)
sys.exit(1 if broken else 0)
