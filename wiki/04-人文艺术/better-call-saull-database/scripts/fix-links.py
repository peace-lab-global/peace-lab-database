#!/usr/bin/env python3
"""
自动修复知识库内部死链。

策略（保守优先）：
1. 仅在“同一模块（一级目录）内存在唯一同名文件”时自动重写相对路径
2. 若原链接已明确指向某个一级模块（如 ../telecom-fraud/xxx.md），
   允许在该目标模块内做唯一同名匹配（属于“层级写错”类死链）
3. 其余死链 → 输出到待人工处理清单（绝不跨模块猜测语义）

用法：
    python3 scripts/fix-links.py           # 演习模式，只报告
    python3 scripts/fix-links.py --apply   # 实际写入修改
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".claude", ".crush", ".cleanup-backup", "node_modules",
             ".github", "scripts", "exports"}


def find_md_files():
    md_files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.endswith(".md"):
                md_files.append(Path(dirpath) / f)
    return md_files


def build_basename_index(md_files):
    """basename -> [绝对路径列表]"""
    index = defaultdict(list)
    for p in md_files:
        index[p.name].append(p)
    return index


def module_of(path):
    """返回文件相对仓库根的一级目录名"""
    rel = path.relative_to(ROOT)
    return rel.parts[0] if len(rel.parts) > 1 else ""


def resolve_target(src_file, link, basename_index, top_modules):
    """尝试为死链找到正确目标，返回新的相对链接或 None"""
    basename = os.path.basename(link)
    if not basename.endswith(".md"):
        # 目录链接或非 md 链接，不自动处理
        return None
    candidates = basename_index.get(basename, [])
    if not candidates:
        return None

    # 判断原链接是否显式指向某个一级模块
    intended_module = None
    for part in Path(link).parts:
        if part in top_modules:
            intended_module = part
            break

    allowed_module = intended_module or module_of(src_file)
    candidates = [c for c in candidates if module_of(c) == allowed_module]
    if len(candidates) != 1:
        return None

    target = candidates[0]
    rel = os.path.relpath(target, src_file.parent)
    if not rel.startswith("."):
        rel = "./" + rel
    return rel.replace(os.sep, "/")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="实际写入修改")
    args = parser.parse_args()

    md_files = find_md_files()
    basename_index = build_basename_index(md_files)
    top_modules = {p.name for p in ROOT.iterdir() if p.is_dir() and p.name not in SKIP_DIRS}

    fixed, unresolved = [], []

    for filepath in md_files:
        try:
            content = filepath.read_text(encoding="utf-8")
        except Exception:
            continue

        new_content = content
        for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)', content):
            raw_link = m.group(2)
            link = raw_link.split("#")[0]
            anchor = raw_link[len(link):]
            if not link or link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = (filepath.parent / link) if not link.startswith("/") else Path(str(ROOT) + link)
            if os.path.exists(os.path.normpath(target)):
                continue

            new_link = resolve_target(filepath, link, basename_index, top_modules)
            rel_src = filepath.relative_to(ROOT)
            if new_link:
                old_md = f"[{m.group(1)}]({raw_link})"
                new_md = f"[{m.group(1)}]({new_link}{anchor})"
                new_content = new_content.replace(old_md, new_md)
                fixed.append((str(rel_src), link, new_link))
            else:
                unresolved.append((str(rel_src), link))

        if args.apply and new_content != content:
            filepath.write_text(new_content, encoding="utf-8")

    mode = "已修复" if args.apply else "可修复（演习）"
    print(f"{mode}: {len(fixed)} 个")
    for src, old, new in fixed:
        print(f"  {src}: {old} -> {new}")
    print(f"\n无法自动解析（需人工处理）: {len(unresolved)} 个")
    for src, link in unresolved:
        print(f"  {src}: ({link})")

    sys.exit(0)


if __name__ == "__main__":
    main()
