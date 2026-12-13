#!/usr/bin/env python3
"""
Panna Arts Database - Comprehensive Quality Check Script
Performs automated quality checks across 10 dimensions.
"""

import os
import re
import sys
import yaml
import datetime
import filecmp
import subprocess
from pathlib import Path
from collections import defaultdict


class QualityReport:
    def __init__(self):
        self.issues = {"ERROR": [], "WARNING": [], "INFO": []}
        self.stats = defaultdict(int)

    def add(self, level, message):
        self.issues[level].append(message)
        self.stats[f"{level}_count"] += 1

    def print_summary(self):
        total = sum(len(v) for v in self.issues.values())
        print(f"\n{'='*60}")
        print(f"Quality Check Complete: {total} issues found")
        print(f"  ERROR:   {len(self.issues['ERROR'])}")
        print(f"  WARNING: {len(self.issues['WARNING'])}")
        print(f"  INFO:    {len(self.issues['INFO'])}")
        print(f"{'='*60}\n")

    def print_details(self):
        for level in ["ERROR", "WARNING", "INFO"]:
            if self.issues[level]:
                print(f"\n{level}: ({len(self.issues[level])})")
                for issue in self.issues[level]:
                    print(f"  - {issue}")


class QualityChecker:
    def __init__(self, root_dir="."):
        self.root = Path(root_dir).resolve()
        self.report = QualityReport()
        self.today = datetime.date.today()

        self.categories = {
            "00-FoundationStudies": {
                "count": 5,
                "core_names": {
                    "01-DrawingFoundation": "核心训练方法.md",
                    "02-DesignFoundation": "构成与视觉语言.md",
                    "03-SpatialDynamics": "空间建构与模型.md",
                    "04-CriticalTheoryIntro": "批判性阅读与写作.md",
                    "05-ArtHistorySurvey": "图像分析与研究方法.md",
                },
            },
            "01-FineArts": {"count": 9, "core_name": "核心技法.md"},
            "02-Design": {"count": 9, "core_name": "设计基础理论.md"},
            "03-MusicDance": {"count": 6, "core_name": "核心技法与表演训练.md"},
            "04-TheatreFilmTV": {"count": 8, "core_name": "核心技法与创作训练.md"},
            "05-ArtTheory": {"count": 2, "core_name": "研究方法与学术写作.md"},
            "06-NewMediaArts": {"count": 5, "core_name": "技术基础与工具链.md"},
            "07-ArtInstituteGlobal": {"special": True},
            "08-ArtEducation": {"count": 2, "core_name": "教学方法与课程设计.md"},
            "09-CuratorialMuseum": {"count": 2, "core_name": "策展方法与展览实务.md"},
            "10-Interdisciplinary": {"count": 2, "core_name": None},
            "11-ThematicCollections": {"thematic": True},
        }

        self.standard_docs = [
            "专业介绍.md",
            "课程体系与学年规划.md",
            "核心理论与批判性思维.md",
            "实践项目与工作室.md",
            "毕业要求与职业发展.md",
        ]

        self.allowed_doc_types = [
            "专业介绍",
            "课程体系与学年规划",
            "核心理论与批判性思维",
            "实践项目与工作室",
            "毕业要求与职业发展",
            "基础核心文档",
            "院校指南",
        ]

    # ------------------------------------------------------------------
    # Task 2: Document Matrix Completeness
    # ------------------------------------------------------------------
    def check_document_matrix(self):
        print("[Task 2] Checking document matrix completeness...")
        total_expected = 0
        total_actual = 0

        for cat, info in self.categories.items():
            cat_dir = self.root / cat
            if not cat_dir.exists():
                self.report.add("ERROR", f"Missing category directory: {cat}")
                continue

            if info.get("special"):
                # 07-ArtInstituteGlobal: 5 root docs + 4 regions
                root_docs = [f for f in cat_dir.iterdir() if f.suffix == ".md"]
                regions = [d for d in cat_dir.iterdir() if d.is_dir() and d.name[0].isdigit()]
                region_docs = 0
                for r in regions:
                    region_docs += len([f for f in r.iterdir() if f.suffix == ".md"])
                expected = 5 + 4  # 5 root + 4 regions (1 doc each)
                actual = len(root_docs) + region_docs
                total_expected += expected
                total_actual += actual
                if actual != expected:
                    self.report.add(
                        "WARNING",
                        f"{cat}: {actual} docs (expected {expected})",
                    )
                continue

            if info.get("thematic"):
                # 11-ThematicCollections: 专题式组织，每个专题文件夹含自由命名的文档
                # 不强制 6 文档矩阵，只检查文档数量合理（>= 3）
                subs = [d for d in cat_dir.iterdir() if d.is_dir() and d.name[0].isdigit()]
                for sub in subs:
                    mds = {f.name for f in sub.iterdir() if f.suffix == ".md"}
                    sub_count = len(mds)
                    total_actual += sub_count
                    total_expected += max(sub_count, 3)  # 容错：至少 3 篇
                    if sub_count < 3:
                        self.report.add(
                            "WARNING",
                            f"{cat}/{sub.name}: only {sub_count} docs (thematic expects >= 3)",
                        )
                continue

            core_name = info.get("core_name")
            core_names_map = info.get("core_names")
            subs = [d for d in cat_dir.iterdir() if d.is_dir() and d.name[0].isdigit()]

            if len(subs) != info["count"]:
                self.report.add(
                    "ERROR",
                    f"{cat}: {len(subs)} specialties (expected {info['count']})",
                )

            for sub in subs:
                mds = {f.name for f in sub.iterdir() if f.suffix == ".md"}
                expected_set = set(self.standard_docs)
                if core_names_map:
                    core = core_names_map.get(sub.name)
                else:
                    core = core_name
                if core:
                    expected_set.add(core)

                # Interdisciplinary has custom core doc names
                if cat == "10-Interdisciplinary":
                    expected_set.discard(core_name)
                    if sub.name == "01-ArtAndTechnology":
                        expected_set.add("技术工具链详解.md")
                    elif sub.name == "02-SocialPracticeArt":
                        expected_set.add("田野方法与协作工具包.md")

                missing = expected_set - mds
                extra = mds - expected_set
                total_expected += len(expected_set)
                total_actual += len(mds & expected_set)

                if missing:
                    self.report.add(
                        "ERROR",
                        f"{cat}/{sub.name} missing: {', '.join(missing)}",
                    )
                if extra:
                    self.report.add(
                        "INFO",
                        f"{cat}/{sub.name} extra files: {', '.join(extra)}",
                    )

        self.report.add("INFO", f"Document matrix: {total_actual}/{total_expected} expected docs found")

    # ------------------------------------------------------------------
    # Task 3: YAML Frontmatter Compliance
    # ------------------------------------------------------------------
    def check_frontmatter(self):
        print("[Task 3] Checking YAML Frontmatter compliance...")
        total = 0
        valid = 0
        missing_fm = 0

        required_fields = ["title", "category", "subcategory", "doc_type", "last_updated", "tags"]

        for root, dirs, files in os.walk(self.root):
            if any(skip in root for skip in (".git", "site", "src", "__pycache__", ".comate", "node_modules", "dist", ".venv", ".astro")):
                continue
            for f in files:
                if not f.endswith(".md"):
                    continue
                path = Path(root) / f
                rel = path.relative_to(self.root)

                # Skip non-specialty docs
                if str(rel).startswith("docs/"):
                    continue
                if f in ["README.md", "CHANGELOG.md", "CONTRIBUTING.md", "TEMPLATES.md", "tags.md", "ASSESSMENT.md"]:
                    continue
                if "assets" in str(rel):
                    continue

                total += 1
                try:
                    content = path.read_text(encoding="utf-8")
                except Exception as e:
                    self.report.add("ERROR", f"Cannot read {rel}: {e}")
                    continue

                if not content.startswith("---"):
                    missing_fm += 1
                    self.report.add("ERROR", f"No Frontmatter: {rel}")
                    continue

                parts = content.split("---", 2)
                if len(parts) < 3:
                    self.report.add("ERROR", f"Malformed Frontmatter: {rel}")
                    continue

                try:
                    fm = yaml.safe_load(parts[1])
                except Exception as e:
                    self.report.add("ERROR", f"YAML error in {rel}: {e}")
                    continue

                if not fm:
                    self.report.add("ERROR", f"Empty Frontmatter: {rel}")
                    continue

                valid += 1

                # Check required fields
                for field in required_fields:
                    if field not in fm:
                        self.report.add("ERROR", f"{rel} missing field: {field}")

                # Check doc_type
                if "doc_type" in fm and fm["doc_type"] not in self.allowed_doc_types:
                    self.report.add(
                        "ERROR",
                        f"{rel} invalid doc_type: {fm['doc_type']}",
                    )

                # Check last_updated format and date
                if "last_updated" in fm:
                    try:
                        d = datetime.datetime.strptime(fm["last_updated"], "%Y-%m-%d").date()
                        if d > self.today:
                            self.report.add(
                                "WARNING",
                                f"{rel} future date: {fm['last_updated']}",
                            )
                    except ValueError:
                        self.report.add(
                            "ERROR",
                            f"{rel} invalid last_updated: {fm['last_updated']}",
                        )

                # Check tags count
                if "tags" in fm and isinstance(fm["tags"], list):
                    if not (3 <= len(fm["tags"]) <= 8):
                        self.report.add(
                            "WARNING",
                            f"{rel} tags count {len(fm['tags'])} (expected 3-8)",
                        )

        self.report.add("INFO", f"Frontmatter: {valid}/{total} valid, {missing_fm} missing")

    # ------------------------------------------------------------------
    # Task 4: Navigation (.pages) Completeness
    # ------------------------------------------------------------------
    def check_pages_files(self):
        print("[Task 4] Checking .pages navigation files...")
        expected_pages = 0
        actual_pages = 0

        for cat, info in self.categories.items():
            cat_dir = self.root / cat
            if not cat_dir.exists():
                continue

            # Category-level .pages
            expected_pages += 1
            if (cat_dir / ".pages").exists():
                actual_pages += 1
            else:
                self.report.add("ERROR", f"Missing {cat}/.pages")

            if info.get("special"):
                # Region-level .pages
                for region_dir in cat_dir.iterdir():
                    if region_dir.is_dir() and region_dir.name[0].isdigit():
                        expected_pages += 1
                        if (region_dir / ".pages").exists():
                            actual_pages += 1
                        else:
                            self.report.add("ERROR", f"Missing {cat}/{region_dir.name}/.pages")
                continue

            if info.get("thematic"):
                # 11-ThematicCollections: 专题级 .pages
                for sub in cat_dir.iterdir():
                    if sub.is_dir() and sub.name[0].isdigit():
                        expected_pages += 1
                        if (sub / ".pages").exists():
                            actual_pages += 1
                        else:
                            self.report.add("ERROR", f"Missing {cat}/{sub.name}/.pages")
                continue

            # Specialty-level .pages
            for sub in cat_dir.iterdir():
                if sub.is_dir() and sub.name[0].isdigit():
                    expected_pages += 1
                    if (sub / ".pages").exists():
                        actual_pages += 1
                    else:
                        self.report.add("ERROR", f"Missing {cat}/{sub.name}/.pages")

        # Validate YAML syntax
        yaml_errors = 0
        for pages_file in self.root.rglob(".pages"):
            if "src" in pages_file.relative_to(self.root).parts:
                continue
            try:
                yaml.safe_load(pages_file.read_text())
            except Exception as e:
                yaml_errors += 1
                self.report.add("ERROR", f"YAML error in {pages_file.relative_to(self.root)}: {e}")

        self.report.add("INFO", f".pages files: {actual_pages}/{expected_pages} found, {yaml_errors} YAML errors")

    # ------------------------------------------------------------------
    # Task 5: Content Quality
    # ------------------------------------------------------------------
    def check_content_quality(self):
        print("[Task 5] Checking content quality...")
        placeholders = ["[XX-", "[院校", "[专业", "[能力", "[课程", "[阶段名]", "[描述]"]
        heading_pattern = re.compile(r"^(#{2,3})\s+(.+?)\s*$", re.MULTILINE)
        # 剔除中文章节序号与英文副标题，归一化后比较标题是否重复
        heading_prefix = re.compile(r"^[一二三四五六七八九十]+、|^模块[一二三四五六七八九十]+[：:]|^\d+[\.、]\s*")
        heading_suffix = re.compile(r"[（(][^（（()]*[）)]\s*$")
        thin_docs = 0
        placeholder_docs = 0
        todo_docs = 0
        dup_heading_docs = 0
        stray_copies = 0

        for root, dirs, files in os.walk(self.root):
            if any(skip in root for skip in (".git", "site", "src", "__pycache__", ".comate", "node_modules", "dist", ".venv", ".astro")):
                continue
            for f in files:
                if not f.endswith(".md"):
                    continue
                path = Path(root) / f
                rel = path.relative_to(self.root)

                # macOS Finder 副本残留（如 "专业介绍 2.md"）
                if re.search(r" \d+\.md$", f):
                    stray_copies += 1
                    self.report.add("ERROR", f"Stray duplicate copy: {rel}")
                    continue

                if f in ["TEMPLATES.md", "tags.md"]:
                    continue
                if "assets" in str(rel):
                    continue

                try:
                    content = path.read_text(encoding="utf-8")
                except:
                    continue

                lines = [l for l in content.split("\n") if l.strip()]
                if len(lines) < 50 and f not in ["README.md", "CHANGELOG.md", "CONTRIBUTING.md"]:
                    thin_docs += 1
                    self.report.add("WARNING", f"Thin content ({len(lines)} lines): {rel}")

                for ph in placeholders:
                    if ph in content:
                        placeholder_docs += 1
                        self.report.add("ERROR", f"Placeholder '{ph}' found in {rel}")
                        break

                if "TODO" in content.upper() or "FIXME" in content.upper():
                    todo_docs += 1
                    self.report.add("WARNING", f"TODO/FIXME found in {rel}")

                # 文档内重复章节标题检测（批量扩充脚本可能造成同一章节出现两版）
                seen = {}
                dups = set()
                for m in heading_pattern.finditer(content):
                    normalized = heading_prefix.sub("", m.group(2))
                    normalized = heading_suffix.sub("", normalized).strip()
                    if not normalized:
                        continue
                    if normalized in seen:
                        dups.add(normalized)
                    seen[normalized] = True
                if dups:
                    dup_heading_docs += 1
                    self.report.add(
                        "WARNING",
                        f"Duplicate headings in {rel}: {', '.join(sorted(dups))}",
                    )

        self.report.add("INFO", f"Content quality: {thin_docs} thin, {placeholder_docs} with placeholders, {todo_docs} with TODO/FIXME, {dup_heading_docs} with duplicate headings, {stray_copies} stray copies")

    # ------------------------------------------------------------------
    # Task 6: Internal Link Validity
    # ------------------------------------------------------------------
    def check_links(self):
        print("[Task 6] Checking internal link validity...")
        link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
        broken = 0
        checked = 0

        for root, dirs, files in os.walk(self.root):
            if any(skip in root for skip in (".git", "site", "src", "__pycache__", ".comate", "node_modules", "dist", ".venv", ".astro")):
                continue
            for f in files:
                if not f.endswith(".md"):
                    continue
                path = Path(root) / f
                rel = path.relative_to(self.root)

                if f == "TEMPLATES.md":
                    continue

                try:
                    content = path.read_text(encoding="utf-8")
                except:
                    continue

                for match in link_pattern.finditer(content):
                    text, url = match.groups()
                    if url.startswith(("http", "#", "mailto:")):
                        continue
                    checked += 1
                    abs_path = (path.parent / url).resolve()
                    if not abs_path.exists():
                        broken += 1
                        self.report.add(
                            "ERROR",
                            f"Broken link: {rel} -> {url}",
                        )

        self.report.add("INFO", f"Links: {broken}/{checked} broken internal links")

    # ------------------------------------------------------------------
    # Task 7: Resource File Integrity
    # ------------------------------------------------------------------
    def check_resources(self):
        print("[Task 7] Checking resource file integrity...")
        img_refs = 0
        missing_imgs = 0
        img_pattern = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

        for root, dirs, files in os.walk(self.root):
            if any(skip in root for skip in (".git", "site", "src", "__pycache__", ".comate", "node_modules", "dist", ".venv", ".astro")):
                continue
            for f in files:
                if not f.endswith(".md"):
                    continue
                path = Path(root) / f
                try:
                    content = path.read_text(encoding="utf-8")
                except:
                    continue

                for match in img_pattern.finditer(content):
                    alt, url = match.groups()
                    if url.startswith("http"):
                        continue
                    img_refs += 1
                    abs_path = (path.parent / url).resolve()
                    if not abs_path.exists():
                        missing_imgs += 1
                        self.report.add(
                            "ERROR",
                            f"Missing image: {path.relative_to(self.root)} -> {url}",
                        )

        # Check assets directories
        assets_dir = self.root / "assets" / "images"
        if assets_dir.exists():
            img_count = len([f for f in assets_dir.iterdir() if f.is_file()])
        else:
            img_count = 0
            self.report.add("WARNING", "assets/images/ directory not found")

        self.report.add("INFO", f"Resources: {missing_imgs}/{img_refs} missing images, {img_count} images in assets/images/")

    # ------------------------------------------------------------------
    # Task 8: MkDocs Build Health
    # ------------------------------------------------------------------
    def check_mkdocs_build(self):
        print("[Task 8] Skipping MkDocs check (project migrated to Astro)...")
        self.report.add("INFO", "MkDocs check skipped — project uses Astro static site generator")

    # ------------------------------------------------------------------
    # Task 9: Directory Sync & Metadata Consistency
    # ------------------------------------------------------------------
    def check_sync_and_metadata(self):
        print("[Task 9] Checking README metadata...")
        sync_issues = 0
        readme = self.root / "README.md"

        # docs/ sync check skipped — project uses Astro, content lives at top-level
        self.report.add("INFO", "docs/ sync check skipped — Astro reads content from top-level dirs")

        # Check README stats
        if readme.exists():
            content = readme.read_text(encoding="utf-8")
            # Count actual specialties
            actual_specialties = 0
            for cat, info in self.categories.items():
                cat_dir = self.root / cat
                if not cat_dir.exists():
                    continue
                if info.get("special"):
                    actual_specialties += 1  # ArtInstituteGlobal itself
                else:
                    subs = [d for d in cat_dir.iterdir() if d.is_dir() and d.name[0].isdigit()]
                    actual_specialties += len(subs)

            # Count actual MD files (excluding docs/ and meta files)
            actual_mds = 0
            for root_dir, dirs, files in os.walk(self.root):
                if any(skip in root_dir for skip in (".git", "site", "src", "docs", "node_modules", "dist", ".venv", ".astro", "__pycache__", ".comate")):
                    continue
                for f in files:
                    if f.endswith(".md") and f not in ["README.md", "CHANGELOG.md", "CONTRIBUTING.md", "TEMPLATES.md", "tags.md"]:
                        actual_mds += 1

            # Parse README stats
            import re
            m = re.search(r"总专业数[：:]\s*(\d+)", content)
            if m:
                readme_specialties = int(m.group(1))
                if readme_specialties != actual_specialties:
                    self.report.add(
                        "WARNING",
                        f"README says {readme_specialties} specialties, actual: {actual_specialties}",
                    )

            m = re.search(r"总文档数[：:]\s*(\d+)", content)
            if m:
                readme_docs = int(m.group(1))
                if readme_docs != actual_mds:
                    self.report.add(
                        "WARNING",
                        f"README says {readme_docs} docs, actual: {actual_mds}",
                    )

        self.report.add("INFO", f"Sync check: {sync_issues} issues found")

    # ------------------------------------------------------------------
    # Task 10: Script Health
    # ------------------------------------------------------------------
    def check_scripts(self):
        print("[Task 10] Checking script health...")
        scripts_dir = self.root / "scripts"
        if not scripts_dir.exists():
            self.report.add("WARNING", "scripts/ directory not found")
            return

        errors = 0
        for f in scripts_dir.iterdir():
            if f.suffix == ".py":
                try:
                    compile(f.read_text(), str(f), "exec")
                except SyntaxError as e:
                    errors += 1
                    self.report.add("ERROR", f"Syntax error in {f.name}: {e}")
                except Exception as e:
                    errors += 1
                    self.report.add("ERROR", f"Error in {f.name}: {e}")

        self.report.add("INFO", f"Scripts: {errors} syntax errors found")

    # ------------------------------------------------------------------
    # Main Runner
    # ------------------------------------------------------------------
    def run_all(self):
        print("=" * 60)
        print("Panna Arts Database - Comprehensive Quality Check")
        print("=" * 60)

        self.check_document_matrix()
        self.check_frontmatter()
        self.check_pages_files()
        self.check_content_quality()
        self.check_links()
        self.check_resources()
        self.check_mkdocs_build()
        self.check_sync_and_metadata()
        self.check_scripts()

        self.report.print_details()
        self.report.print_summary()

        return len(self.report.issues["ERROR"]) == 0


if __name__ == "__main__":
    checker = QualityChecker()
    success = checker.run_all()
    sys.exit(0 if success else 1)
