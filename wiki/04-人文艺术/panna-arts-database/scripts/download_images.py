#!/usr/bin/env python3
"""
从 Wikimedia Commons 和 Met Museum Open Access 下载公共领域图片
"""

import requests
import json
from pathlib import Path
import time

ASSETS_DIR = Path("assets/images")
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "PannaArtsBot/1.0 (educational project)"}


def download_file(url: str, dest: Path) -> bool:
    """下载文件到指定路径"""
    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        r.raise_for_status()
        dest.write_bytes(r.content)
        return True
    except Exception as e:
        print(f"  ❌ Failed: {e}")
        return False


def download_wikimedia(filename: str, dest_name: str) -> bool:
    """通过 Wikimedia Commons API 获取图片 URL 并下载"""
    dest = ASSETS_DIR / dest_name
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"⏭️  Skip (exists): {dest_name}")
        return True

    # 查询 imageinfo
    api_url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "titles": f"File:{filename}",
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "format": "json",
        "origin": "*",
    }
    try:
        r = requests.get(api_url, params=params, headers=HEADERS, timeout=15)
        data = r.json()
        pages = data.get("query", {}).get("pages", {})
        for page_id, page in pages.items():
            if "imageinfo" in page:
                img_url = page["imageinfo"][0]["url"]
                print(f"⬇️  Downloading {dest_name} ...")
                if download_file(img_url, dest):
                    print(f"  ✅ Saved ({dest.stat().st_size} bytes)")
                    return True
        print(f"  ⚠️ No imageinfo for: {filename}")
    except Exception as e:
        print(f"  ❌ API error: {e}")
    return False


def download_met(object_id: int, dest_name: str) -> bool:
    """从 Met Museum API 下载图片"""
    dest = ASSETS_DIR / dest_name
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"⏭️  Skip (exists): {dest_name}")
        return True

    api_url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{object_id}"
    try:
        r = requests.get(api_url, headers=HEADERS, timeout=15)
        data = r.json()
        img_url = data.get("primaryImage")
        if img_url:
            print(f"⬇️  Downloading {dest_name} from Met ...")
            if download_file(img_url, dest):
                print(f"  ✅ Saved ({dest.stat().st_size} bytes)")
                return True
        else:
            print(f"  ⚠️ No primaryImage for Met object {object_id}")
    except Exception as e:
        print(f"  ❌ API error: {e}")
    return False


def search_met(query: str) -> list:
    """搜索 Met Museum 并返回 object IDs"""
    api_url = "https://collectionapi.metmuseum.org/public/collection/v1/search"
    params = {"q": query, "hasImages": True, "isPublicDomain": True}
    try:
        r = requests.get(api_url, params=params, headers=HEADERS, timeout=15)
        data = r.json()
        return data.get("objectIDs", [])[:5]
    except Exception as e:
        print(f"  ❌ Search error: {e}")
        return []


def main():
    print("=" * 60)
    print("开始下载公共领域图片")
    print("=" * 60)

    # 1. Wikimedia Commons 图片清单
    wikimedia_files = [
        ("RGB_color_wheel.svg", "02-Design-color-wheel-rgb.svg"),
        ("CIE1931xy_gamut_comparison.svg", "02-Design-gamut-comparison.svg"),
        ("Typographic_grid.svg", "02-Design-typographic-grid.svg"),
        ("Anatomical_Manikin_MET_DP-1421-006.jpg", "00-Foundation-anatomy-manikin.jpg"),
        ("Leonardo_da_Vinci_-_Studies_of_the_Arm_showing_the_Movements_made_by_the_Biceps.jpg", "00-Foundation-leonardo-arm.jpg"),
        ("Lecoq_movement.jpg", "04-Theatre-lecoq-movement.jpg"),
        ("Lighting_positions.svg", "04-Theatre-lighting-positions.svg"),
        ("Violin_CONSTRUCTION.jpg", "03-Music-violin-construction.jpg"),
        ("Piano_mechanism.jpg", "03-Music-piano-mechanism.jpg"),
        ("Stage_(theatre).jpg", "04-Theatre-stage.jpg"),
        ("Dance_notation.jpg", "03-Music-dance-notation.jpg"),
        ("Color_theory_Wheel.svg", "02-Design-color-theory-wheel.svg"),
    ]

    success = 0
    failed = 0

    for filename, dest_name in wikimedia_files:
        if download_wikimedia(filename, dest_name):
            success += 1
        else:
            failed += 1
        time.sleep(0.5)

    # 2. Met Museum 搜索下载
    print("\n--- Met Museum Open Access ---")
    met_queries = [
        ("anatomy drawing leonardo", "00-Foundation-met-anatomy"),
        ("stage design theater", "04-Theatre-met-stage"),
        ("musical instrument violin", "03-Music-met-violin"),
        ("color wheel", "02-Design-met-color"),
    ]

    for query, prefix in met_queries:
        ids = search_met(query)
        if ids:
            obj_id = ids[0]
            dest_name = f"{prefix}-{obj_id}.jpg"
            if download_met(obj_id, dest_name):
                success += 1
            else:
                failed += 1
            time.sleep(0.5)
        else:
            print(f"⚠️ No results for: {query}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"下载完成：成功 {success}，失败 {failed}")
    print("=" * 60)

    # 列出已下载文件
    files = sorted(ASSETS_DIR.iterdir())
    print(f"\nassets/images/ 目录共 {len(files)} 个文件：")
    for f in files:
        print(f"  {f.name} ({f.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
