#!/usr/bin/env python3
"""
sit-music-database 内容校验脚本
================================
检查全库 Markdown 内容文档的元数据一致性与内部链接完整性。

校验项：
  1. front-matter 存在性（每篇内容文档必须以 --- 开头）
  2. 必填字段齐全（title / module / category / difficulty / tags / last_updated）
  3. category 取值合法（见 CATEGORIES）
  4. difficulty 取值合法（见 DIFFICULTIES）
  5. module 字段与文件实际路径一致
  6. 内部相对链接（./xxx.md）目标存在 —— 死链检测
  7. 空文件 / 极小文件检测

用法：
  python3 scripts/validate.py              # 全量校验，打印摘要 + 前 N 条明细
  python3 scripts/validate.py --verbose    # 打印所有问题明细
  python3 scripts/validate.py --quiet      # 只打印汇总数字（适合 CI 判定 exit code）

退出码：
  0 = 全部通过
  1 = 存在错误级问题（ERROR）
  （WARNING 不影响退出码，仅提示）

依赖：仅 Python 标准库。
"""

import os
import re
import sys
import argparse
from pathlib import Path

# ──────────────────────────────────────────────────────────────
# 配置：合法取值（来源：_meta/content-schema.md）
# ──────────────────────────────────────────────────────────────
# schema 定义的 17 类（content-schema.md，2026-07-29 治理后白名单）
CATEGORIES = {
    "instrument", "theory", "history", "pedagogy", "technology",
    "industry", "foundation", "person", "label", "documentary", "event",
    # 2026-07 转正：有真实语义且成规模的分类
    "institution",  # 音乐机构（音乐厅/乐团/院校/制造商）
    "analysis",     # 作品分析案例
    "recording",    # 经典录音评鉴
    "clinical",     # 音乐治疗临床
    "playlist",     # 歌单（10-Playlist 模块）
    "index",        # 导航索引/目录页
}

DIFFICULTIES = {"beginner", "intermediate", "advanced", "expert"}

REQUIRED_FIELDS = ["title", "module", "category", "difficulty", "tags", "last_updated"]

# 内容文档应排除的路径（非内容文件不参与内容校验）
EXCLUDE_DIRS = {".git", "node_modules", "web", "_meta", "_templates", "docs"}
EXCLUDE_FILES = {"README.md", "INDEX.md", "LATEST_TRENDS.md", "CONTRIBUTING.md"}

# 报警阈值
MIN_CONTENT_BYTES = 200  # 小于此值视为可疑空壳


# ──────────────────────────────────────────────────────────────
# 工具函数
# ──────────────────────────────────────────────────────────────
def find_content_files(root: Path):
    """遍历仓库，返回所有内容 .md 文件（已排除元/模板/构建/导航文件）。"""
    files = []
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        parts = rel.parts
        # 排除特定顶层目录
        if parts[0] in EXCLUDE_DIRS:
            continue
        # 排除根级 README/INDEX
        if len(parts) == 1 and parts[0] in EXCLUDE_FILES:
            continue
        # 排除各模块 README（导航文件，已单独处理）
        if parts[-1] == "README.md":
            continue
        files.append(path)
    return files


def parse_front_matter(text: str):
    """
    简易 YAML front-matter 解析（不引入 PyYAML 依赖）。
    返回 (fm_dict, body) 或 (None, text)。
    支持三种值形式：
      - 单行:    key: "value"
      - 列表:    key: [a, b]
      - 多行列表: key:\n  - item1\n  - item2  （记为非空 "__list__" 占位）
    """
    if not text.startswith("---"):
        return None, text
    # 找闭合 ---
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.DOTALL)
    if not m:
        return None, text
    fm_text, body = m.group(1), m.group(2)
    fm = {}
    lines = fm_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        mm = re.match(r'^([a-zA-Z_]+):\s*(.*)$', line)
        if mm:
            key, val = mm.group(1), mm.group(2).strip()
            # 若当前行 value 为空，检查后续是否为多行列表子项
            if val == "":
                # 向后看是否有缩进的 - item
                has_list_items = False
                j = i + 1
                while j < len(lines):
                    nxt = lines[j]
                    # 列表子项：缩进且以 - 开头
                    if re.match(r'^\s+-\s', nxt):
                        has_list_items = True
                        j += 1
                    elif re.match(r'^\s+\S', nxt) and not re.match(r'^[a-zA-Z_]+:', nxt.strip()):
                        # 缩进的续行（非新键），跳过
                        j += 1
                    else:
                        break
                fm[key] = "__list__" if has_list_items else ""
                i = j
            else:
                fm[key] = val
                i += 1
        else:
            i += 1
    return fm, body


def extract_md_links(body: str):
    """提取 markdown 相对链接 ./path（含锚点剥离）。返回 link 列表。"""
    # 匹配 ](./xxx) 形式
    return re.findall(r'\]\((\./[^)]+)\)', body)


def strip_anchor(link: str) -> str:
    """剥离链接锚点 #xxx。"""
    return link.split("#")[0]


# ──────────────────────────────────────────────────────────────
# 校验逻辑
# ──────────────────────────────────────────────────────────────
def validate_file(path: Path, root: Path, errors, warnings):
    """对单个文件执行全部校验。errors/warnings 为输出列表。"""
    rel = path.relative_to(root)
    rel_str = str(rel)
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as e:
        errors.append(f"读取失败: {rel_str} ({e})")
        return

    # ① 极小文件
    if len(text.encode("utf-8")) < MIN_CONTENT_BYTES:
        warnings.append(f"极小文件(<{MIN_CONTENT_BYTES}B): {rel_str}")

    # ② front-matter 存在性
    fm, body = parse_front_matter(text)
    if fm is None:
        errors.append(f"缺 front-matter: {rel_str}")
        return  # 无 fm 则后续字段检查无意义

    # ③ 必填字段
    for field in REQUIRED_FIELDS:
        if field not in fm or not fm[field]:
            errors.append(f"缺必填字段 [{field}]: {rel_str}")

    # ④ category 合法性
    cat = fm.get("category", "")
    # 剥离引号
    cat_clean = cat.strip().strip('"').strip("'")
    # 检测占位符 / 列表误填
    if cat_clean.startswith("[") or cat_clean.startswith("类型") or "|" in cat_clean:
        warnings.append(f"category 为占位符/未填写 [{cat}]: {rel_str}")
    elif cat_clean and cat_clean not in CATEGORIES:
        warnings.append(f"category 不在合法集合 [{cat_clean}]: {rel_str}")

    # ⑤ difficulty 合法性
    diff = fm.get("difficulty", "")
    diff_clean = diff.strip().strip('"').strip("'")
    if diff_clean and ("|" in diff_clean or diff_clean.startswith("beginner") and diff_clean not in DIFFICULTIES):
        warnings.append(f"difficulty 非单值 [{diff}]: {rel_str}")
    elif diff_clean and diff_clean not in DIFFICULTIES:
        warnings.append(f"difficulty 不在合法集合 [{diff_clean}]: {rel_str}")

    # ⑥ module 与路径一致性
    module = fm.get("module", "").strip().strip('"').strip("'")
    if module:
        # module 形如 "04-Musicology" 或 "04-Musicology/12-East-Asian-Popular-Music"
        top_module = module.split("/")[0]
        if parts := rel.parts:
            if parts[0] != top_module:
                errors.append(
                    f"module 与路径不一致: module=[{module}] 路径顶层=[{parts[0]}]: {rel_str}"
                )

    # ⑦ 内部链接死链
    links = extract_md_links(body)
    file_dir = path.parent
    for link in links:
        target_raw = strip_anchor(link)
        if not target_raw.endswith(".md"):
            # 非文档链接（如图片/目录），跳过文档级校验
            continue
        target_path = (file_dir / target_raw).resolve()
        if not target_path.exists():
            errors.append(f"死链 [{link}]: {rel_str}")


def main():
    ap = argparse.ArgumentParser(description="sit-music-database 内容校验")
    ap.add_argument("--verbose", "-v", action="store_true", help="打印所有问题明细")
    ap.add_argument("--quiet", "-q", action="store_true", help="仅打印汇总数字")
    ap.add_argument("--root", default=None, help="仓库根目录（默认脚本上级）")
    args = ap.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    if not args.quiet:
        print(f"校验根目录: {root}\n")

    files = find_content_files(root)
    if not args.quiet:
        print(f"内容文档数: {len(files)}\n")

    errors = []
    warnings = []

    for f in files:
        validate_file(f, root, errors, warnings)

    # ── 汇总 ──────────────────────────────────────────────────
    if not args.quiet:
        print("=" * 60)
        print("校验结果汇总")
        print("=" * 60)
        print(f"  ERROR   (错误，阻断): {len(errors)}")
        print(f"  WARNING (警告，提示): {len(warnings)}")
        print(f"  受检文件:            {len(files)}")
        print()

        if errors:
            print("─" * 40)
            print(f"ERROR 明细 (前 50 条 / 共 {len(errors)}):")
            print("─" * 40)
            for e in errors[:50]:
                print(f"  ✗ {e}")
            if len(errors) > 50 and not args.verbose:
                print(f"  ... 还有 {len(errors) - 50} 条，用 --verbose 查看")
        if args.verbose:
            for e in errors[50:]:
                print(f"  ✗ {e}")

        print()
        if warnings:
            print("─" * 40)
            print(f"WARNING 明细 (前 30 条 / 共 {len(warnings)}):")
            print("─" * 40)
            for w in warnings[:30]:
                print(f"  ⚠ {w}")
            if len(warnings) > 30 and not args.verbose:
                print(f"  ... 还有 {len(warnings) - 30} 条，用 --verbose 查看")
        if args.verbose:
            for w in warnings[30:]:
                print(f"  ⚠ {w}")

        print()
        if not errors:
            print("✅ 无 ERROR：必填字段与链接完整性通过。")
        else:
            print("❌ 存在 ERROR：请修复上述问题。")
        if warnings:
            print(f"ℹ️  {len(warnings)} 条 WARNING（多为 category/difficulty 漂移，建议清理但不阻断）。")

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
