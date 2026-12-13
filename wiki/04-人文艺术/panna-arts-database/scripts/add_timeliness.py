#!/usr/bin/env python3
"""
为易变数据文档添加时效性标注
"""

from pathlib import Path

TIMELINESS_NOTICE = """
> 📅 **数据时效性提示**：本文档中的学费、申请截止日期、语言要求等信息综合自 2025-2026 学年各校官网与招生简章。院校政策可能每年调整，申请前请务必核实目标院校官网最新信息。
"""

TECH_NOTICE = """
> **工具时效性提示**：上述软件版本与功能特性以 2025-2026 年主流版本为参考。创意技术领域迭代迅速，建议在使用前查阅各软件官方文档或社区获取最新功能与兼容性信息。
"""


def add_notice_if_missing(filepath: Path, notice: str, check_keyword: str = None):
    text = filepath.read_text(encoding="utf-8")
    if check_keyword and check_keyword in text:
        return False
    if notice.strip() in text:
        return False
    # 插入到 frontmatter 之后第一个空行之后，或追加到末尾
    lines = text.splitlines()
    insert_idx = 0
    in_fm = False
    fm_ended = False
    for i, line in enumerate(lines):
        if i == 0 and line.strip() == "---":
            in_fm = True
            continue
        if in_fm and line.strip() == "---":
            fm_ended = True
            insert_idx = i + 1
            break
    # 在 frontmatter 结束后空一行插入
    new_lines = lines[:insert_idx] + [""] + [notice.strip()] + [""] + lines[insert_idx:]
    filepath.write_text("\n".join(new_lines), encoding="utf-8")
    return True


def main():
    root = Path(".")
    modified = 0

    # 1. 07-ArtInstituteGlobal 文档
    art_institute_files = list((root / "07-ArtInstituteGlobal").rglob("*.md"))
    art_institute_files = [f for f in art_institute_files if ".git" not in f.parts]
    for fp in art_institute_files:
        if add_notice_if_missing(fp, TIMELINESS_NOTICE, check_keyword="核实各校官网"):
            modified += 1

    # 2. 技术基础与工具链.md
    tech_files = list(root.rglob("技术基础与工具链.md"))
    tech_files = [f for f in tech_files if ".git" not in f.parts]
    for fp in tech_files:
        if add_notice_if_missing(fp, TECH_NOTICE, check_keyword="官方文档"):
            modified += 1

    # 3. 设计基础理论.md（包含软件工具的）
    design_files = list(root.rglob("设计基础理论.md"))
    design_files = [f for f in design_files if ".git" not in f.parts]
    for fp in design_files:
        text = fp.read_text(encoding="utf-8")
        if "软件" in text or "Adobe" in text or "Figma" in text or "工具" in text:
            if add_notice_if_missing(fp, TECH_NOTICE, check_keyword="官方文档"):
                modified += 1

    print(f"已添加时效性标注: {modified} 个文件")


if __name__ == "__main__":
    main()
