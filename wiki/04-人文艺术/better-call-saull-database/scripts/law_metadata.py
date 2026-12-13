#!/usr/bin/env python3
"""
laws/ 模块 frontmatter 解析与校验工具。

保持零三方依赖，供 export-schema.py 与 monitor-law-updates.py 共享。
"""

from __future__ import annotations

import re
from pathlib import Path

DATE_VALUE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PENDING_DATE_VALUES = {"pending"}

LAW_REQUIRED_FIELDS = ("title", "status")
LAW_RECOMMENDED_FIELDS = ("effective_date",)


def _strip_scalar(value: str) -> str:
    return value.strip().strip('"').strip("'")


def parse_frontmatter_text(text: str):
    """提取 Markdown frontmatter，并做轻量 YAML 解析。"""
    if not text.startswith("---"):
        return None

    end = text.find("\n---", 3)
    if end == -1:
        return None

    fm_text = text[3:end].strip()
    result = {}
    current_key = None

    for raw_line in fm_text.splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue

        if re.match(r"^\s*-\s+", line) and current_key:
            if not isinstance(result.get(current_key), list):
                result[current_key] = []
            item = re.sub(r"^\s*-\s+", "", line, count=1)
            result[current_key].append(_strip_scalar(item))
            continue

        if line.startswith(" ") or line.startswith("\t"):
            continue

        if ":" not in line:
            continue

        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        if value == "" or value == "[]":
            result[key] = [] if value == "[]" or key in ("urls", "categories", "tags", "keywords", "years") else ""
        else:
            result[key] = _strip_scalar(value)

        current_key = key

    return result


def extract_frontmatter(path: Path):
    """从文件中读取 frontmatter。"""
    try:
        return parse_frontmatter_text(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def _has_source_reference(frontmatter: dict) -> bool:
    source = frontmatter.get("source")
    if isinstance(source, str) and source.strip():
        return True

    source_code = frontmatter.get("source_code")
    if isinstance(source_code, str) and source_code.strip():
        return True

    urls = frontmatter.get("urls")
    if isinstance(urls, list):
        return any(isinstance(item, str) and item.strip() for item in urls)
    if isinstance(urls, str):
        return bool(urls.strip())

    return False


def validate_laws_frontmatter(frontmatter: dict):
    """返回 (errors, warnings)。"""
    errors = []
    warnings = []

    for field in LAW_REQUIRED_FIELDS:
        if field not in frontmatter or not frontmatter[field]:
            errors.append(f"缺少必填字段: {field}")

    if not _has_source_reference(frontmatter):
        errors.append("缺少来源字段: 需提供 source / source_code / urls 之一")

    effective_date = frontmatter.get("effective_date")
    if effective_date in ("", [], None):
        warnings.append("建议补充字段: effective_date")
    elif isinstance(effective_date, str):
        if effective_date not in PENDING_DATE_VALUES and not DATE_VALUE_RE.match(effective_date):
            warnings.append("effective_date 建议使用 YYYY-MM-DD 或 pending")

    return errors, warnings
