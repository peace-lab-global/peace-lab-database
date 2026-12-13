#!/usr/bin/env python3
"""
按 ## 二级标题切分 Markdown 文件为向量数据库友好的 JSONL 格式。

用法：
    python3 scripts/vector-chunk.py                    # 切分全部
    python3 scripts/vector-chunk.py --module laws      # 仅切分指定模块
    python3 scripts/vector-chunk.py --min-length 100   # 最小切片长度
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def extract_frontmatter(content):
    """提取并返回 (frontmatter_dict, body_text)。"""
    if not content.startswith("---"):
        return {}, content

    end = content.find("---", 3)
    if end == -1:
        return {}, content

    fm_text = content[3:end].strip()
    body = content[end + 3:].strip()

    result = {}
    for line in fm_text.split("\n"):
        if ": " in line and not line.startswith(" "):
            key, _, value = line.partition(": ")
            result[key.strip()] = value.strip().strip('"').strip("'")
    return result, body


def chunk_by_h2(body, filepath, frontmatter, min_length=50):
    """按 ## 二级标题切分文档。"""
    chunks = []
    sections = re.split(r'\n(?=## )', body)

    current_h1 = ""
    for section in sections:
        section = section.strip()
        if not section:
            continue

        # 提取标题
        heading_match = re.match(r'^(#{1,2})\s+(.+)', section)
        if heading_match:
            level = len(heading_match.group(1))
            heading = heading_match.group(2).strip()
            if level == 1:
                current_h1 = heading
                continue
        else:
            heading = ""

        if len(section) < min_length:
            continue

        chunk = {
            "source_file": filepath,
            "h1": current_h1,
            "h2": heading,
            "content": section,
            "metadata": {
                "module": os.path.relpath(filepath, ROOT).split(os.sep)[0],
                "jurisdiction": frontmatter.get("jurisdiction", ""),
                "tags": frontmatter.get("tags", ""),
            },
        }
        chunks.append(chunk)

    # 如果没有二级标题，整篇作为一个 chunk
    if not chunks and len(body) >= min_length:
        chunks.append({
            "source_file": filepath,
            "h1": frontmatter.get("title", ""),
            "h2": "",
            "content": body,
            "metadata": {
                "module": os.path.relpath(filepath, ROOT).split(os.sep)[0],
                "jurisdiction": frontmatter.get("jurisdiction", ""),
                "tags": frontmatter.get("tags", ""),
            },
        })

    return chunks


def main():
    parser = argparse.ArgumentParser(description="切分 Markdown 为 JSONL 向量片段")
    parser.add_argument("--module", help="仅处理指定模块")
    parser.add_argument("--min-length", type=int, default=50, help="最小切片字符数")
    parser.add_argument("--output", default="exports/chunks.jsonl", help="输出文件")
    args = parser.parse_args()

    output_path = ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)

    total_chunks = 0
    total_files = 0

    with open(output_path, "w", encoding="utf-8") as out:
        for dirpath, _, filenames in os.walk(ROOT):
            if any(s in dirpath for s in [".git", ".claude", "node_modules", ".github", "scripts", "docs", "references", "reports", "exports"]):
                continue
            for fname in filenames:
                if not fname.endswith(".md"):
                    continue
                filepath = os.path.join(dirpath, fname)
                rel_path = os.path.relpath(filepath, ROOT)

                if args.module and not rel_path.startswith(args.module):
                    continue

                try:
                    content = open(filepath, encoding="utf-8").read()
                except Exception:
                    continue

                frontmatter, body = extract_frontmatter(content)
                chunks = chunk_by_h2(body, rel_path, frontmatter, args.min_length)

                for chunk in chunks:
                    out.write(json.dumps(chunk, ensure_ascii=False) + "\n")
                    total_chunks += 1

                if chunks:
                    total_files += 1

    print(f"切分完成: {total_files} 个文件 → {total_chunks} 个片段 → {output_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
