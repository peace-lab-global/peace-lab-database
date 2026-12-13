#!/usr/bin/env python3
"""
导出知识库 Markdown frontmatter 为 JSON 格式，支持结构化数据消费。

用法：
    python3 scripts/export-schema.py                  # 导出全部
    python3 scripts/export-schema.py --validate-only  # 仅校验（错误失败，建议项仅提示）
    python3 scripts/export-schema.py --module laws    # 仅导出指定模块
"""

import argparse
import json
import os
import sys
from pathlib import Path

from law_metadata import extract_frontmatter, validate_laws_frontmatter

ROOT = Path(__file__).resolve().parent.parent

# 各模块必填字段
REQUIRED_FIELDS = {
    "laws": ["title", "status"],
    "law-cases": ["case_id", "case_name", "tags"],
    "forensic-medicine": ["title", "discipline", "difficulty"],
}

# 所有模块通用可选字段
OPTIONAL_FIELDS = [
    "author", "date", "categories", "tags", "keywords",
    "jurisdiction", "source_code", "urls", "verified_at",
]

METADATA_COVERAGE_TARGETS = {
    "law-cases": {"min_ratio": 0.05},
    "forensic-medicine": {"min_ratio": 0.05},
}


def get_module_name(filepath, root):
    """从文件路径推断模块名。"""
    rel = os.path.relpath(filepath, root)
    parts = rel.split(os.sep)
    if len(parts) <= 1:
        return None
    if parts[0] in ("scripts", "docs", "references", "reports", ".github"):
        return None
    return parts[0]


def validate_frontmatter(fm, module):
    """校验 frontmatter 是否包含必填字段。"""
    errors = []
    warnings = []

    if module == "laws":
        return validate_laws_frontmatter(fm)

    required = REQUIRED_FIELDS.get(module, [])
    for field in required:
        if field not in fm or not fm[field]:
            errors.append(f"缺少必填字段: {field}")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description="导出知识库 frontmatter 为 JSON")
    parser.add_argument("--validate-only", action="store_true", help="仅校验，不导出")
    parser.add_argument("--module", help="仅处理指定模块")
    parser.add_argument("--output", default="exports", help="输出目录")
    args = parser.parse_args()

    output_dir = ROOT / args.output
    if not args.validate_only:
        output_dir.mkdir(exist_ok=True)

    modules = {}
    module_markdown_totals = {}
    module_frontmatter_totals = {}
    total_files = 0
    total_errors = 0
    total_warnings = 0
    coverage_warnings = []

    for dirpath, _, filenames in os.walk(ROOT):
        if any(s in dirpath for s in [".git", ".claude", "node_modules", ".github", "scripts", "docs", "references", "reports"]):
            continue
        for fname in filenames:
            if not fname.endswith(".md"):
                continue
            filepath = os.path.join(dirpath, fname)
            module = get_module_name(filepath, ROOT)
            if module is None:
                continue
            if args.module and module != args.module:
                continue

            total_files += 1
            module_markdown_totals[module] = module_markdown_totals.get(module, 0) + 1
            fm = extract_frontmatter(Path(filepath))
            if fm is None:
                continue
            module_frontmatter_totals[module] = module_frontmatter_totals.get(module, 0) + 1

            if module not in modules:
                modules[module] = []

            rel_path = os.path.relpath(filepath, ROOT)
            entry = {"file": rel_path, "frontmatter": fm}
            modules[module].append(entry)

            errors, warnings = validate_frontmatter(fm, module)
            if errors:
                total_errors += len(errors)
                for err in errors:
                    print(f"  ❌ {rel_path}: {err}")
            if warnings:
                total_warnings += len(warnings)
                for warning in warnings:
                    print(f"  ⚠️  {rel_path}: {warning}")

    for module, total in sorted(module_markdown_totals.items()):
        frontmatter_count = module_frontmatter_totals.get(module, 0)
        if total == 0:
            continue
        policy = METADATA_COVERAGE_TARGETS.get(module, {})
        min_ratio = policy.get("min_ratio")
        coverage_ratio = frontmatter_count / total
        if min_ratio is not None and coverage_ratio < min_ratio:
            coverage_warnings.append(
                f"{module}: frontmatter 覆盖率 {frontmatter_count}/{total} "
                f"({coverage_ratio:.1%})，低于目标 {min_ratio:.0%}；建议优先从模板和新增文件开始接入"
            )

    if args.validate_only:
        target_modules = [m for m in sorted(module_markdown_totals) if m in METADATA_COVERAGE_TARGETS]
        if target_modules:
            print("\n重点模块 frontmatter 覆盖率:")
            for module in target_modules:
                total = module_markdown_totals[module]
                frontmatter_count = module_frontmatter_totals.get(module, 0)
                print(f"  - {module}: {frontmatter_count}/{total}")

        for warning in coverage_warnings:
            print(f"  ⚠️  {warning}")

        print(
            f"\n校验完成: {total_files} 个文件, {total_errors} 个错误, "
            f"{total_warnings + len(coverage_warnings)} 个建议"
        )
        sys.exit(1 if total_errors > 0 else 0)

    # 导出 JSON
    for module, entries in modules.items():
        out_file = output_dir / f"{module}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump({"module": module, "count": len(entries), "files": entries}, f, ensure_ascii=False, indent=2)
        print(f"  ✅ {module}: {len(entries)} 个文件 → {out_file.relative_to(ROOT)}")

    # 导出汇总
    summary = {
        "total_files": total_files,
        "total_modules": len(modules),
        "modules": {m: len(e) for m, e in modules.items()},
        "coverage": {
            module: {
                "markdown_files": module_markdown_totals.get(module, 0),
                "frontmatter_files": module_frontmatter_totals.get(module, 0),
            }
            for module in sorted(module_markdown_totals)
        },
        "validation": {
            "errors": total_errors,
            "warnings": total_warnings + len(coverage_warnings),
        },
    }
    with open(output_dir / "summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n导出完成: {total_files} 个文件, {len(modules)} 个模块 → {output_dir.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
