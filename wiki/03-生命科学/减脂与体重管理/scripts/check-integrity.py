#!/usr/bin/env python3
"""
Fat Looser Database — 完整性检查脚本

用法：
    python3 scripts/check-integrity.py            # 默认检查全部
    python3 scripts/check-integrity.py --strict   # 任何问题都以非零码退出（用于 CI）

检查项：
    1. 内部 .md 链接是否指向真实存在的文件（断链检测）
    2. 内容文件结构合规性（H1 + 块引用摘要 + 分隔符 + 导航页脚）
    3. 导航页脚格式一致性（内容文件应为多行 `> **导航**`）
    4. 残留占位符检测（TODO / 待填充 / 占位）
    5. 代码块围栏配对（` ``` ` 必须成对出现）

退出码：
    0 = 全部通过
    1 = 发现问题（仅当 --strict 时影响 CI）
"""
import argparse
import glob
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 排除：非内容文件（配置/脚本本身）
EXCLUDE_FILES = {
    'AGENTS.md', '模板.md', '项目完整性评估.md',
}
EXCLUDE_DIRS = {'.git', 'scripts', '.crush', '.claude', '.mimosa', '.skills', '.v2c', '.video_agent'}

LINK_RE = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
H1_RE = re.compile(r'^#\s+\S')


def is_content_file(path: str) -> bool:
    """是否为需要做结构合规检查的内容文件（排除 README/附录/配置）。"""
    rel = os.path.relpath(path, ROOT)
    if rel in EXCLUDE_FILES:
        return False
    if any(part in EXCLUDE_DIRS for part in rel.split(os.sep)):
        return False
    if '/附录/' in rel or rel.startswith('附录/'):
        return False
    if os.path.basename(path) == 'README.md':
        return False
    return True


def collect_files():
    all_md = [
        os.path.join(ROOT, f) for f in
        glob.glob('**/*.md', recursive=True)
        if '.git' not in f
    ]
    all_md = [f for f in all_md if not any(p in f for p in EXCLUDE_DIRS)]
    content = [f for f in all_md if is_content_file(f)]
    return all_md, content


def check_links(all_md):
    """检查所有 .md 内部链接是否解析到真实文件。跳过代码块内的链接。"""
    issues = []
    checked = 0
    for f in all_md:
        rel = os.path.relpath(f, ROOT)
        with open(f, encoding='utf-8') as fh:
            lines = fh.readlines()
        in_code = False
        for lineno, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith('```'):
                in_code = not in_code
                continue
            if in_code:
                continue
            for m in LINK_RE.finditer(line):
                target = m.group(2).split('#')[0].strip()
                if not target or target.startswith(('http', 'mailto')):
                    continue
                if not target.endswith('.md'):
                    continue
                checked += 1
                resolved = os.path.normpath(
                    os.path.join(os.path.dirname(f), target))
                if not os.path.exists(resolved):
                    issues.append(f"  断链: {rel}:{lineno} -> {target}")
    return checked, issues


def check_structure(content_files):
    """检查内容文件的结构合规性。"""
    issues = []
    for f in content_files:
        rel = os.path.relpath(f, ROOT)
        with open(f, encoding='utf-8') as fh:
            content = fh.read()
            lines = content.split('\n')

        first_real = next((l for l in lines if l.strip()), '')
        if not first_real.startswith('# '):
            issues.append(f"  缺 H1 标题: {rel}")

        # 第二个非空元素应为块引用摘要
        idx = lines.index(first_real) if first_real in lines else 0
        after = lines[idx + 1:]
        second = next((l for l in after if l.strip()), '')
        if not second.startswith('>'):
            issues.append(f"  缺块引用摘要: {rel}")

        # 摘要后应有 ---
        if '---' not in content[:600]:
            issues.append(f"  缺分隔符(---): {rel}")

        # 导航页脚
        if '**导航**' not in content and '**相关链接**' not in content:
            issues.append(f"  缺导航页脚: {rel}")
    return issues


def check_footer_format(content_files):
    """检查内容文件页脚是否为多行 `> **导航**` 格式（非单行紧凑式）。"""
    issues = []
    pattern = re.compile(r'>\s*\*\*导航\*\*\s*-')
    for f in content_files:
        rel = os.path.relpath(f, ROOT)
        with open(f, encoding='utf-8') as fh:
            for lineno, line in enumerate(fh, 1):
                if pattern.search(line):
                    issues.append(
                        f"  单行紧凑式页脚（应改为多行）: {rel}:{lineno}")
    return issues


def check_placeholders(all_md):
    """检测残留占位符。"""
    issues = []
    pattern = re.compile(r'TODO|TBD|待补充|待填充|占位符|XXX{3,}')
    for f in all_md:
        rel = os.path.relpath(f, ROOT)
        with open(f, encoding='utf-8') as fh:
            for lineno, line in enumerate(fh, 1):
                # 跳过描述性提及（如本脚本/模板/评估报告中对"占位符"的说明）
                if rel in EXCLUDE_FILES:
                    continue
                if pattern.search(line):
                    issues.append(f"  占位符: {rel}:{lineno}: {line.strip()[:80]}")
    return issues


def check_code_fences(all_md):
    """检查代码围栏是否成对。"""
    issues = []
    for f in all_md:
        rel = os.path.relpath(f, ROOT)
        with open(f, encoding='utf-8') as fh:
            count = sum(1 for line in fh if line.strip().startswith('```'))
        if count % 2 != 0:
            issues.append(f"  代码围栏不成对: {rel}（{count} 个 ```）")
    return issues


def main():
    parser = argparse.ArgumentParser(
        description='Fat Looser Database 完整性检查')
    parser.add_argument('--strict', action='store_true',
                        help='发现问题则以非零码退出（用于 CI）')
    args = parser.parse_args()

    all_md, content_files = collect_files()
    print(f"扫描文件: {len(all_md)} 个（其中内容文件 {len(content_files)} 个）")
    print("=" * 60)

    all_issues = []

    checked, link_issues = check_links(all_md)
    print(f"\n[1] 内部链接检查: 扫描 {checked} 个 .md 链接")
    if link_issues:
        print(f"    发现 {len(link_issues)} 处断链:")
        for i in link_issues[:20]:
            print(i)
        all_issues.extend(link_issues)
    else:
        print("    ✓ 全部有效")

    struct_issues = check_structure(content_files)
    print(f"\n[2] 结构合规检查（{len(content_files)} 个内容文件）")
    if struct_issues:
        print(f"    发现 {len(struct_issues)} 处问题:")
        for i in struct_issues[:20]:
            print(i)
        all_issues.extend(struct_issues)
    else:
        print("    ✓ 全部合规")

    footer_issues = check_footer_format(content_files)
    print(f"\n[3] 页脚格式检查")
    if footer_issues:
        print(f"    发现 {len(footer_issues)} 处单行紧凑式（应改多行）:")
        for i in footer_issues:
            print(i)
        all_issues.extend(footer_issues)
    else:
        print("    ✓ 全部为多行格式")

    placeholder_issues = check_placeholders(all_md)
    print(f"\n[4] 占位符检测")
    if placeholder_issues:
        print(f"    发现 {len(placeholder_issues)} 处:")
        for i in placeholder_issues[:20]:
            print(i)
        all_issues.extend(placeholder_issues)
    else:
        print("    ✓ 无占位符")

    fence_issues = check_code_fences(all_md)
    print(f"\n[5] 代码围栏配对检查")
    if fence_issues:
        print(f"    发现 {len(fence_issues)} 处不成对:")
        for i in fence_issues:
            print(i)
        all_issues.extend(fence_issues)
    else:
        print("    ✓ 全部成对")

    print("\n" + "=" * 60)
    if all_issues:
        print(f"✗ 共发现 {len(all_issues)} 处问题")
        sys.exit(1 if args.strict else 0)
    else:
        print("✓ 所有检查通过")
        sys.exit(0)


if __name__ == '__main__':
    main()
