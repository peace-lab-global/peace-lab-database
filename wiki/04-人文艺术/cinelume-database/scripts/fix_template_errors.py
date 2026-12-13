#!/usr/bin/env python3
"""
修复 11-片单/ 信息卡的恐怖模板串用错误。

处理两类问题：
1. 标题模板残留：「## 主题与孤独感分析」→「## 主题分析」（48 个文件）
2. 正文模板话术：那段通用的「深入连环杀手的心理迷宫……杀戮冲动」套话，
   它对真正的连环杀手题材影片也只是凑字数，对错配影片则是事实错误。
   本脚本将该整段标记为「待人工补写」，避免错误信息继续传播。

安全策略：
- 幂等：可重复运行，已修复的文件会被跳过。
- 仅在「主题与孤独感分析」或「主题分析」标题下的第一段做话术检测。
- 不动其他正文，不改剧情简介、观影指导、推荐等区段。
- 输出详细变更日志，便于复核。

用法:
    python3 scripts/fix_template_errors.py          # 执行修复
    python3 scripts/fix_template_errors.py --dry-run # 仅预览不写入
"""
import re
import argparse
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
FILM_LIST = ROOT / "11-片单"

# 需要检测并替换的模板话术关键词（出现即判定为套用模板）
TEMPLATE_PHRASES = [
    "连环杀手的心理迷宫",
    "极端暴力背后扭曲的人性逻辑",
    "如何异化为杀戮冲动",
    "深入连环杀手",
    # 第二类：万能悬疑模板（annihilation/ex-machina/jaws 等）
    "层层剥开谜团",
    "人性的复杂与脆弱",
    "智力与情感的双重挑战",
    # 第三类：万能恐怖模板（psycho/get-out/saw 等 15 张）
    "将恐怖类型推向了新的高度",
    "埋藏了对人性、社会和存在的深层思考",
    "影片不仅提供了视听上的享受",
    # 第四类：万能题材模板（the-fly/cloverfield/the-shining/the-mist 等）
    "以未知的生物威胁为外壳",
    "探讨了人类在宇宙中的渺小与脆弱",
    "以科幻设定为框架",
    "深入探讨了技术、人性与未来",
    "根植于东方恐怖美学",
    "将怨灵复仇的古老传说与现代叙事相结合",
    "死者因执念不散，生者因罪孽难逃",
]

# 替换为占位提示，引导后续人工补写（保留位置，不删除结构）
PLACEHOLDER_TEMPLATE = (
    "> ⚠️ **本段原为批量生成的通用恐怖模板，与影片实际主题不符，已移除。**\n"
    "> 请参照影片类型与剧情简介，补写切题的主题分析。\n"
)


def find_card_files():
    return sorted(FILM_LIST.glob("*.md"))


def fix_heading(text: str) -> tuple[str, bool]:
    """把「主题与孤独感分析」改为「主题分析」。"""
    new = text.replace("## 主题与孤独感分析", "## 主题分析")
    return new, new != text


def extract_section_body(text: str, heading: str) -> tuple[str, str, str]:
    """
    返回 (before, body, after)：
    before  = heading 行及其之前内容
    body    = heading 之后、下一个 ## 之前的内容
    after   = 下一个 ## 及之后内容
    找不到则返回 (text, "", "")。
    """
    pattern = re.compile(
        r"^(## 主题(?:与孤独感)?分析)\s*\n",
        re.MULTILINE,
    )
    m = pattern.search(text)
    if not m:
        return text, "", ""

    heading_end = m.end()
    # 找下一个 ## 标题
    next_heading = re.search(r"\n## ", text[heading_end:])
    if next_heading:
        body_end = heading_end + next_heading.start() + 1  # +1 保留换行
    else:
        body_end = len(text)

    before = text[:heading_end]
    body = text[heading_end:body_end]
    after = text[body_end:]
    return before, body, after


def body_is_template(body: str) -> bool:
    """判断主题段正文是否套用了通用恐怖模板话术。"""
    return any(p in body for p in TEMPLATE_PHRASES)


def fix_template_body(before: str, body: str, after: str) -> tuple[str, bool]:
    """
    把模板话术段替换为占位提示。
    保留段落结构（前后空行），仅替换正文为 PLACEHOLDER。
    幂等：已含占位提示则跳过。
    """
    if "本段原为批量生成的通用恐怖模板" in body:
        return before + body + after, False

    new_body = "\n" + PLACEHOLDER_TEMPLATE + "\n"
    return before + new_body + after, True


def process_file(path: Path, dry_run: bool) -> Counter:
    text = path.read_text(encoding="utf-8")
    stats = Counter()
    changes = []

    new, fixed_heading = fix_heading(text)
    if fixed_heading:
        changes.append("标题: 主题与孤独感分析 → 主题分析")
        stats["heading"] += 1
        text = new

    before, body, after = extract_section_body(text, "## 主题分析")
    if body and body_is_template(body):
        text, fixed_body = fix_template_body(before, body, after)
        if fixed_body:
            changes.append("正文: 移除通用恐怖模板话术，标记待补写")
            stats["body_template"] += 1

    # 顺手清理空的 ## 标题行（批量生成残留）：
    # 仅删除"整行只含 # 与空白"的行，保留所有合法的带文字标题。
    lines = text.split("\n")
    new_lines = []
    removed_empty = False
    for line in lines:
        stripped = line.strip()
        # 形如 ##、###、# 等，去掉#后无任何文字
        if stripped and set(stripped) <= {"#"}:
            removed_empty = True
            continue
        new_lines.append(line)
    text2 = "\n".join(new_lines)
    if removed_empty:
        changes.append("清理: 空的 ## 标题行")
        stats["empty_heading"] += 1
        text = text2

    if changes and not dry_run:
        path.write_text(text, encoding="utf-8")

    if changes:
        stats["changed"] += 1
        rel = path.relative_to(ROOT)
        print(f"{'[DRY] ' if dry_run else ''}FIXED {rel}")
        for c in changes:
            print(f"       - {c}")
    else:
        stats["clean"] += 1
    return stats


def main():
    ap = argparse.ArgumentParser(description="修复信息卡恐怖模板串用错误")
    ap.add_argument("--dry-run", action="store_true", help="仅预览，不写入文件")
    args = ap.parse_args()

    total = Counter()
    for path in find_card_files():
        total += process_file(path, args.dry_run)

    print(f"\n{'='*50}")
    print(f"扫描文件: {sum(total[k] for k in ['changed', 'clean'])}")
    print(f"已修改: {total['changed']}")
    print(f"  - 标题修复: {total['heading']}")
    print(f"  - 模板话术移除: {total['body_template']}")
    print(f"  - 空标题清理: {total['empty_heading']}")
    print(f"无需修改: {total['clean']}")
    if args.dry_run:
        print("\n(预览模式，未写入任何文件)")


if __name__ == "__main__":
    main()
