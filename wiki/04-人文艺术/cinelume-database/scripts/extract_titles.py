#!/usr/bin/env python3
"""Extract all film/TV/documentary titles from the Cinelume project."""

import os
import re
from collections import defaultdict

# Directories to skip
SKIP_DIRS = {'.git', '.qoder', '.kimi', 'film-cards', '__pycache__', '.venv', 'venv'}

# Regex patterns
CHINESE_TITLE_RE = re.compile(r'《([^》]{2,60})》')
ENGLISH_TITLE_RE = re.compile(r'\*([A-Z][A-Za-z0-9\s:\-\'"().,&!?]+?)\*')
H1_RE = re.compile(r'^#\s+(.+)$', re.MULTILINE)
YEAR_RE = re.compile(r'\((19\d{2}|20\d{2})\)')

# Known non-film words to filter
NON_FILM_WORDS = {
    '电影', '电视剧', '纪录片', '分析', '综述', '概述', '导读', '指南',
    '推荐', '清单', '列表', '目录', '前言', '后记', '附录', '结语',
    '学习路径', '术语表', '参考书目', '推荐阅读', '核心概念',
    '基本原则', '基础知识', '理论框架', '实践技巧', '案例研究',
    '历史回顾', '当代趋势', '未来展望', '方法论', '操作手册',
    '第一部分', '第二部分', '第一章', '第二章', '第一节', '第二节',
    '一、', '二、', '三、', '四、', '五、', '六、', '七、', '八、', '九、', '十、',
    '总结', '引言', '正文', '结论', '讨论', '注释', '参考文献',
    '闪灵',  # We'll keep this, it's a film
}

def is_likely_film_title(title):
    """Heuristic to determine if a Chinese title is likely a film/TV title."""
    if len(title) < 2 or len(title) > 40:
        return False
    # Skip if it's just a category name
    category_words = {'电影', '电视剧', '纪录片', '类型', '风格', '流派', '理论', '概念'}
    if title in category_words:
        return False
    # Skip obvious non-titles
    skip_patterns = [
        r'^(第[一二三四五六七八九十\d]+[章节部分])',
        r'^[\d\s\.]+$',  # Just numbers
        r'^(推荐|指南|清单|目录|前言|后记|附录|术语表)',
    ]
    for pattern in skip_patterns:
        if re.match(pattern, title):
            return False
    return True

def extract_from_file(filepath):
    """Extract titles from a single markdown file."""
    results = {
        'chinese_titles': set(),
        'english_titles': set(),
        'h1_subjects': set(),
        'filename_hint': None,
    }
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"  Error reading {filepath}: {e}")
        return results
    
    # Extract Chinese titles from 《》
    for match in CHINESE_TITLE_RE.finditer(content):
        title = match.group(1).strip()
        if is_likely_film_title(title):
            results['chinese_titles'].add(title)
    
    # Extract H1 heading subjects
    for match in H1_RE.finditer(content):
        h1 = match.group(1).strip()
        # Look for 《》 in H1
        for tmatch in CHINESE_TITLE_RE.finditer(h1):
            title = tmatch.group(1).strip()
            if is_likely_film_title(title):
                results['h1_subjects'].add(title)
        # Also check if H1 itself looks like a film title (e.g., file is an analysis)
        if '·' in h1:
            parts = h1.split('·')
            for part in parts:
                part = part.strip()
                if is_likely_film_title(part):
                    results['h1_subjects'].add(part)
    
    # Extract English italicized titles
    for match in ENGLISH_TITLE_RE.finditer(content):
        title = match.group(1).strip()
        if len(title) > 3 and len(title) < 80:
            # Check if near a year
            surrounding = content[max(0, match.start()-20):min(len(content), match.end()+20)]
            if YEAR_RE.search(surrounding):
                results['english_titles'].add(title)
    
    # Filename hint
    basename = os.path.basename(filepath)
    if basename.endswith('.md'):
        basename = basename[:-3]
        # Patterns like "51-驱魔人解析.md"
        parts = basename.split('-')
        if len(parts) >= 2:
            # Try to extract meaningful part
            film_slug = '-'.join(p for p in parts if p not in {'analysis', 'overview', 'guide', 'case', 'study'})
            if film_slug and film_slug != basename:
                results['filename_hint'] = film_slug.replace('-', ' ').title()
    
    return results

def main():
    project_root = os.getcwd()
    all_files = []
    
    for root, dirs, files in os.walk(project_root):
        # Skip hidden/special dirs
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in SKIP_DIRS]
        for f in files:
            if f.endswith('.md'):
                all_files.append(os.path.join(root, f))
    
    print(f"Found {len(all_files)} markdown files.")
    
    # Structure: directory -> filepath -> extracted data
    all_titles_by_dir = defaultdict(lambda: defaultdict(dict))
    all_unique_titles = set()
    
    for filepath in sorted(all_files):
        rel_path = os.path.relpath(filepath, project_root)
        dir_name = os.path.dirname(rel_path).split(os.sep)[0] if os.path.dirname(rel_path) else 'root'
        
        results = extract_from_file(filepath)
        
        # Combine all titles from this file
        file_titles = set()
        file_titles.update(results['chinese_titles'])
        file_titles.update(results['h1_subjects'])
        
        if file_titles:
            all_titles_by_dir[dir_name][rel_path] = {
                'titles': sorted(file_titles),
                'english': sorted(results['english_titles']),
                'filename_hint': results['filename_hint'],
            }
            all_unique_titles.update(file_titles)
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"EXTRACTION SUMMARY")
    print(f"{'='*60}")
    print(f"Total unique Chinese titles found: {len(all_unique_titles)}")
    print(f"\nBreakdown by directory:")
    
    for dir_name in sorted(all_titles_by_dir.keys()):
        files = all_titles_by_dir[dir_name]
        dir_titles = set()
        for fdata in files.values():
            dir_titles.update(fdata['titles'])
        print(f"\n  📁 {dir_name}/ — {len(files)} files, ~{len(dir_titles)} unique titles")
    
    # Print all unique titles sorted
    print(f"\n{'='*60}")
    print(f"ALL UNIQUE TITLES ({len(all_unique_titles)})")
    print(f"{'='*60}")
    for title in sorted(all_unique_titles):
        print(f"  · {title}")
    
    # Save to report file
    report_path = '标题提取报告.md'
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"# Extracted Film/TV Titles Report\n\n")
        f.write(f"**Total markdown files scanned**: {len(all_files)}\n\n")
        f.write(f"**Total unique Chinese titles found**: {len(all_unique_titles)}\n\n")
        
        f.write("## Breakdown by Directory\n\n")
        for dir_name in sorted(all_titles_by_dir.keys()):
            files = all_titles_by_dir[dir_name]
            dir_titles = set()
            for fdata in files.values():
                dir_titles.update(fdata['titles'])
            f.write(f"### {dir_name}/ ({len(files)} files, {len(dir_titles)} unique titles)\n\n")
            for filepath, fdata in sorted(files.items()):
                if fdata['titles']:
                    f.write(f"- `{filepath}`\n")
                    for t in fdata['titles']:
                        f.write(f"  - 《{t}》\n")
            f.write("\n")
        
        f.write("## All Unique Titles (Alphabetical)\n\n")
        for title in sorted(all_unique_titles):
            f.write(f"- 《{title}》\n")
    
    print(f"\n📄 Report saved to: {report_path}")

if __name__ == '__main__':
    main()
