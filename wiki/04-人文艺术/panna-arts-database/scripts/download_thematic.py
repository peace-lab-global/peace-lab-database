#!/usr/bin/env python3
"""
中观与唯识艺术专题 · 资源下载脚本

下载本专题涉及的图片（开放许可 + 版权敏感）与开放学术 PDF。
- A 类（开放许可）：assets/images/，可在 markdown 正文引用
- B 类（版权敏感）：assets/images/_restricted/，仅本地参考，正文不引用
- C 类（开放学术 PDF）：assets/pdfs/

每张图片附带 .license.md 旁车文件，记录来源 URL / 许可 / 艺术家 / 年代 / 收藏机构
（弥补现有 download_images.py / download_artworks.py 无版权元数据的缺陷）。

约定仿 scripts/download_images.py：
- 幂等（已存在且 >1KB 跳过）
- 限速（time.sleep 0.5s）
- UA: PannaArtsBot/1.0 (educational project)
- 命名前缀: 11-Thematic-
"""

import requests
import time
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "assets" / "images"
RESTRICTED_DIR = IMG_DIR / "_restricted"
PDF_DIR = ROOT / "assets" / "pdfs"
IMG_DIR.mkdir(parents=True, exist_ok=True)
RESTRICTED_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "PannaArtsBot/1.0 (educational project; panna-arts-database)"}

# ------------------------------------------------------------------
# 资源清单
# ------------------------------------------------------------------

# A 类：开放许可图片（Wikimedia Commons CC-BY-SA / 公共领域 / 博物馆开放数据）
# 字段: (wikimedia_filename 或直链, dest_name, source_url, license, artist, year, collection, kind)
# kind: "wikimedia" 走 Commons API；"direct" 直链下载
OPEN_IMAGES = [
    {
        "dest": "11-Thematic-nalanda-ruins.jpg",
        "kind": "wikimedia",
        "wikimedia": "Temple 12 - Nalanda Mahavihara (21).jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Temple_12_-_Nalanda_Mahavihara_(21).jpg",
        "license": "CC-BY-SA 4.0",
        "artist": "Wikimedia 摄影者",
        "year": "现代摄影（遗址为 5-12 世纪）",
        "collection": "Wikimedia Commons（那烂陀遗址 Site 12）",
        "subject": "那烂陀寺遗址",
        "work_id": "12",
    },
    {
        "dest": "11-Thematic-giant-wild-goose-pagoda.jpg",
        "kind": "wikimedia",
        "wikimedia": "Giant Wild Goose Pagoda.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Giant_Wild_Goose_Pagoda.jpg",
        "license": "CC-BY-SA 4.0",
        "artist": "Wikimedia 摄影者",
        "year": "塔始建于 652 年（现代摄影）",
        "collection": "西安大慈恩寺",
        "subject": "大雁塔（大慈恩寺）",
        "work_id": "14",
    },
    {
        "dest": "11-Thematic-xuanzang-pagoda.jpg",
        "kind": "wikimedia",
        "wikimedia": "Xuanzang Pagoda 1.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Xuanzang_Pagoda_1.jpg",
        "license": "CC-BY-SA 4.0",
        "artist": "Wikimedia 摄影者",
        "year": "塔建于 669 年（现代摄影）",
        "collection": "西安兴教寺",
        "subject": "兴教寺玄奘塔",
        "work_id": "15",
    },
    {
        "dest": "11-Thematic-samye-monastery.jpg",
        "kind": "wikimedia",
        "wikimedia": "Samye Monastery, Tibet.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Samye_Monastery,_Tibet.jpg",
        "license": "CC-BY-SA 3.0",
        "artist": "Wikimedia 摄影者",
        "year": "寺建于 779 年（现代摄影）",
        "collection": "西藏山南桑耶寺",
        "subject": "桑耶寺（印藏中观交流起点）",
        "work_id": "18",
    },
    {
        "dest": "11-Thematic-dacien-temple.jpg",
        "kind": "wikimedia",
        "wikimedia": "Da Ci'en Temple, Xi'an, China, 2007.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Da_Ci%27en_Temple,_Xi%27an,_China,_2007.jpg",
        "license": "CC-BY-SA 2.0",
        "artist": "Wikimedia 摄影者",
        "year": "寺始建于 648 年（现代摄影）",
        "collection": "西安大慈恩寺（法相宗祖庭）",
        "subject": "大慈恩寺（玄奘译经道场）",
        "work_id": "14b",
    },
]

# A 类补充：2026-06-22 深挖 Wikimedia 公共领域/开放许可核心作品
# 用于为 8 篇纯文字文档补图（解决评估问题 1）
OPEN_IMAGES_CORE = [
    # === 中观祖师篇 ===
    {
        "dest": "11-Thematic-nagarjuna-sichuan-museum.jpg",
        "kind": "wikimedia",
        "wikimedia": "Nagarjuna, Tibet, 1644-1911 AD - Sichuan Provincial Museum - Chengdu, China - DSC04486.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Nagarjuna,_Tibet,_1644-1911_AD_-_Sichuan_Provincial_Museum_-_Chengdu,_China_-_DSC04486.jpg",
        "license": "Public domain",
        "artist": "佚名藏地画师",
        "year": "1644-1911（西藏唐卡）",
        "collection": "四川博物院",
        "subject": "龙树菩萨唐卡（中观祖师代表作）",
        "work_id": "1b",
    },
    {
        "dest": "11-Thematic-nagarjuna-aryadeva-great-scholastics.jpg",
        "kind": "wikimedia",
        "wikimedia": "Nagarjuna and Aryadeva as Two Great Indian Buddhist Scholastics - Google Art Project.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Nagarjuna_and_Aryadeva_as_Two_Great_Indian_Buddhist_Scholastics_-_Google_Art_Project.jpg",
        "license": "Public domain",
        "artist": "藏地画师",
        "year": "约 18-19 世纪",
        "collection": "Google Art Project",
        "subject": "龙树与提婆（师承关系的视觉表达）",
        "work_id": "2b",
    },
    {
        "dest": "11-Thematic-hemis-mahasiddhas.jpg",
        "kind": "wikimedia",
        "wikimedia": "Hemis Mahasiddhas 3.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Hemis_Mahasiddhas_3.jpg",
        "license": "CC-BY-SA 4.0",
        "artist": "拉达克 Hemis 寺画师",
        "year": "传统壁画（现代摄影）",
        "collection": "拉达克 Hemis 寺",
        "subject": "八十四大成就者壁画（含龙树等中观论师）",
        "work_id": "4b",
    },
    # === 玄奘像篇 ===
    {
        "dest": "11-Thematic-xuanzang-traveling.jpg",
        "kind": "wikimedia",
        "wikimedia": "Xuanzang w.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Xuanzang_w.jpg",
        "license": "Public domain",
        "artist": "佚名画师",
        "year": "传统行旅像",
        "collection": "Wikimedia Commons",
        "subject": "玄奘三藏行旅像（背经箧、持拂尘，取经原型）",
        "work_id": "8b",
    },
    # === 现代与当代回应篇 ===
    {
        "dest": "11-Thematic-roerich-padmasambhava.jpg",
        "kind": "wikimedia",
        "wikimedia": "Padmasambhava (N.Roerich).jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Padmasambhava_(N.Roerich).jpg",
        "license": "Public domain",
        "artist": "Nicholas Roerich（1874-1947）",
        "year": "20 世纪初",
        "collection": "Wikimedia Commons",
        "subject": "Padmasambhava（莲花生）—— 20 世纪东方灵性绘画代表",
        "work_id": "30b",
    },
    {
        "dest": "11-Thematic-malevich-suprematism.jpg",
        "kind": "wikimedia",
        "wikimedia": "Kazimir Malevich - Suprematism - Google Art Project.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Kazimir_Malevich_-_Suprematism_-_Google_Art_Project.jpg",
        "license": "Public domain",
        "artist": "Kazimir Malevich（1879-1935）",
        "year": "1916（至上主义）",
        "collection": "Google Art Project",
        "subject": "Malevich 至上主义（比 Reinhardt 更早的『空』视觉实验）",
        "work_id": "30c",
    },
    # === 导论篇（专题主视觉）===
    {
        "dest": "11-Thematic-nagarjuna-with-mahasiddhas.jpg",
        "kind": "wikimedia",
        "wikimedia": "Nagarjuna with 84 mahasiddha.jpg",
        "source_url": "https://commons.wikimedia.org/wiki/File:Nagarjuna_with_84_mahasiddha.jpg",
        "license": "Public domain",
        "artist": "藏地画师",
        "year": "传统唐卡",
        "collection": "Wikimedia Commons",
        "subject": "龙树与八十四大成就者（专题主视觉）",
        "work_id": "5b",
    },
]

# B 类：版权敏感图片（仅本地参考，不进 git 公开仓，正文不引用）
RESTRICTED_IMAGES = [
    {
        "dest": "11-Thematic-nagarjuna-thangka-palace.html",
        "kind": "page_snapshot",
        "url": "https://www.dpm.org.cn/collection/religion/230979.html",
        "source_url": "https://www.dpm.org.cn/collection/religion/230979.html",
        "license": "故宫博物院藏品页快照（教育合理使用，仅本地参考）",
        "artist": "佚名藏地画师",
        "year": "17 世纪",
        "collection": "故宫博物院",
        "subject": "印度大成就者龙树唐卡（藏品页快照）",
        "work_id": "1",
    },
    {
        "dest": "11-Thematic-nagarjuna-aryadeva-rubin.jpg",
        "kind": "direct",
        "url": "https://rubinmuseum.org/collection/c2006-66-167/",
        "source_url": "https://rubinmuseum.org/collection/c2006-66-167/",
        "license": "Rubin Museum 馆藏（版权所有，仅本地参考）",
        "artist": "康区画师（司徒班钦画稿摹本）",
        "year": "19 世纪",
        "collection": "Rubin Museum (C2006.66.167)",
        "subject": "龙树与提婆唐卡",
        "work_id": "2",
    },
    {
        "dest": "11-Thematic-xuanzang-nara.html",
        "kind": "page_snapshot",
        "url": "https://www.narahaku.go.jp/chinese/collection/950-0.html",
        "source_url": "https://www.narahaku.go.jp/chinese/collection/950-0.html",
        "license": "奈良国立博物馆藏品页快照（重要文化财，仅本地参考）",
        "artist": "镰仓时代画师",
        "year": "镰仓时代（13-14 世纪）",
        "collection": "奈良国立博物馆",
        "subject": "玄奘三藏像（藏品页快照）",
        "work_id": "8",
    },
    {
        "dest": "11-Thematic-reinhardt-abstract.html",
        "kind": "page_snapshot",
        "url": "https://www.moma.org/collection/works/79788",
        "source_url": "https://www.moma.org/collection/works/79788",
        "license": "MoMA 藏品页快照（艺术家版权，仅本地参考）",
        "artist": "Ad Reinhardt",
        "year": "1960-1963",
        "collection": "MoMA",
        "subject": "Abstract Painting（藏品页快照）",
        "work_id": "30",
    },
]

# C 类：开放学术 PDF
OPEN_PDFS = [
    {
        "dest": "11-Thematic-xuanzang-portrait-dpm.pdf",
        "url": "https://www.dpm.org.cn/Uploads/File/2018/06/05/u5b1672d3d4099.pdf",
        "source_url": "https://www.dpm.org.cn/Uploads/File/2018/06/05/u5b1672d3d4099.pdf",
        "title": "玄奘画像解读（孟嗣徽）",
        "author": "孟嗣徽",
        "publisher": "故宫博物院院刊",
        "license": "故宫公开学术 PDF",
        "subject": "玄奘像图像学",
    },
    {
        "dest": "11-Thematic-xuanzang-east-asia-wong.pdf",
        "url": "https://uva.theopenscholar.com/files/dorothy-wong/files/21_8.pdf",
        "source_url": "https://uva.theopenscholar.com/files/dorothy-wong/files/21_8.pdf",
        "title": "以东亚玄奘画像为中心审视圣僧神化历程",
        "author": "Dorothy C. Wong",
        "publisher": "弗吉尼亚大学 OpenScholar",
        "license": "开放学术 PDF",
        "subject": "东亚玄奘画像谱系",
    },
    {
        "dest": "11-Thematic-nagarjuna-season-dpm.pdf",
        "url": "https://www.dpm.org.cn/Uploads/File/2019/11/30/u5de23132c1202.pdf",
        "source_url": "https://www.dpm.org.cn/Uploads/File/2019/11/30/u5de23132c1202.pdf",
        "title": "七月节令殊胜之龙树菩萨",
        "author": "故宫博物院",
        "publisher": "故宫博物院",
        "license": "故宫公开学术 PDF",
        "subject": "龙树菩萨（中观祖师）",
    },
]


# ------------------------------------------------------------------
# 下载函数
# ------------------------------------------------------------------

def write_license_sidecar(dest: Path, meta: dict):
    """为每张图片写 .license.md 旁车文件，记录完整版权元数据。"""
    sidecar = dest.with_suffix(dest.suffix + ".license.md")
    lines = [
        f"# {meta.get('subject', dest.stem)}",
        "",
        "| 字段 | 内容 |",
        "|------|------|",
    ]
    for k, label in [
        ("source_url", "来源 URL"),
        ("license", "版权 / 许可"),
        ("artist", "艺术家 / 作者"),
        ("year", "年代"),
        ("collection", "收藏机构"),
        ("subject", "主题"),
        ("work_id", "作品索引编号"),
    ]:
        if k in meta:
            lines.append(f"| {label} | {meta[k]} |")
    lines += [
        "",
        f"> 本文件下载自 `{meta.get('source_url', '')}`，仅用于 `panna-arts-database` 教育项目本地参考。",
        f"> 若版权状态为受限，**不得在公开仓库的 markdown 正文中引用**，亦不得商用。",
        f"> 收录时间：{time.strftime('%Y-%m-%d', time.localtime())}",
    ]
    sidecar.write_text("\n".join(lines), encoding="utf-8")


def download_file(url: str, dest: Path, referer: str | None = None, allow_html: bool = False) -> bool:
    """通用下载，带超时与 referer（应对博物馆反爬）。allow_html 允许保存 HTML 页面快照。"""
    try:
        headers = dict(HEADERS)
        if referer:
            headers["Referer"] = referer
            headers["Accept"] = "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
        r = requests.get(url, headers=headers, timeout=30, allow_redirects=True)
        r.raise_for_status()
        content = r.content
        if len(content) < 1000:
            print(f"  ⚠️ File too small ({len(content)} bytes), possibly an error page")
            return False
        ctype = r.headers.get("Content-Type", "")
        is_html = "text/html" in ctype
        if is_html and not allow_html:
            print(f"  ⚠️ Unexpected HTML (expected image/pdf): {ctype}")
            return False
        if not any(t in ctype for t in ("image", "pdf", "octet-stream", "html")):
            print(f"  ⚠️ Unexpected Content-Type: {ctype}")
            return False
        dest.write_bytes(content)
        return True
    except Exception as e:
        print(f"  ❌ Failed: {e}")
        return False


def download_wikimedia(filename: str, dest: Path) -> str | None:
    """通过 Wikimedia Commons API 获取真实图片 URL，返回直链（用于 source_url 记录）。"""
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"  ⏭️  Skip (exists): {dest.name}")
        return None
    api_url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "titles": f"File:{filename}",
        "prop": "imageinfo",
        "iiprop": "url|size|mime|extmetadata",
        "format": "json",
        "origin": "*",
    }
    try:
        r = requests.get(api_url, params=params, headers=HEADERS, timeout=15)
        data = r.json()
        pages = data.get("query", {}).get("pages", {})
        for page_id, page in pages.items():
            if "imageinfo" in page:
                info = page["imageinfo"][0]
                img_url = info["url"]
                print(f"  ⬇️  Downloading {dest.name} from Wikimedia ...")
                if download_file(img_url, dest):
                    print(f"  ✅ Saved ({dest.stat().st_size} bytes)")
                    return img_url
        print(f"  ⚠️ No imageinfo for: {filename}")
    except Exception as e:
        print(f"  ❌ Wikimedia API error: {e}")
    return None


def compress_if_large(dest: Path, max_width: int = 2000, max_size_mb: float = 3.0) -> bool:
    """若图片体积超标，压缩为缩略图，原图归档到 _originals/。需要 Pillow。"""
    size_mb = dest.stat().st_size / (1024 * 1024)
    if size_mb <= max_size_mb:
        return False  # 无需压缩
    try:
        from PIL import Image
    except ImportError:
        print(f"  ⚠️ Pillow 不可用，跳过压缩（原图 {size_mb:.1f}MB 保留）")
        return False
    # 归档原图
    originals = dest.parent / "_originals"
    originals.mkdir(exist_ok=True)
    archived = originals / dest.name
    dest.rename(archived)
    # 压缩
    img = Image.open(archived)
    w, h = img.size
    if w > max_width:
        ratio = max_width / w
        img = img.resize((max_width, int(h * ratio)), Image.LANCZOS)
    img.save(dest, "JPEG", quality=85, optimize=True)
    new_mb = dest.stat().st_size / (1024 * 1024)
    print(f"  🗜️  Compressed {size_mb:.1f}MB → {new_mb:.1f}MB (orig archived to _originals/)")
    return True


def process_image(meta: dict, dest_dir: Path) -> tuple[int, int]:
    """处理单张图片：下载 + 写许可旁车。返回 (success, fail)。"""
    dest = dest_dir / meta["dest"]
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"  ⏭️  Skip (exists): {meta['dest']}")
        write_license_sidecar(dest, meta)  # 确保旁车存在
        return (1, 0)

    print(f"  ⬇️  {meta['dest']}")
    ok = False
    if meta["kind"] == "wikimedia":
        real_url = download_wikimedia(meta["wikimedia"], dest)
        if real_url:
            ok = True
            meta["source_url"] = real_url  # 用真实图链覆盖
    elif meta["kind"] == "direct":
        # 给博物馆请求加 referer（自身页面），绕过基本反爬
        ref = meta.get("source_url", meta["url"])
        if download_file(meta["url"], dest, referer=ref):
            print(f"  ✅ Saved ({dest.stat().st_size} bytes)")
            ok = True
    elif meta["kind"] == "page_snapshot":
        # 对于无法直链下载的博物馆藏品页，保存页面 HTML 快照作为本地元数据
        html_dest = dest.with_suffix(".html")
        if download_file(meta["url"], html_dest, referer=meta["source_url"], allow_html=True):
            print(f"  ✅ Saved page snapshot ({html_dest.stat().st_size} bytes)")
            ok = True

    if ok:
        write_license_sidecar(dest, meta)
        # 压缩大图（评估改进 5.2）
        compress_if_large(dest)
        return (1, 0)
    else:
        # 失败也写一个旁车，标注"下载失败"
        meta_failed = dict(meta)
        meta_failed["license"] = f"下载失败（{meta.get('license', '')}）— 见外链"
        write_license_sidecar(dest, meta_failed)
        return (0, 1)


def process_pdf(meta: dict) -> tuple[int, int]:
    """处理单个 PDF。"""
    dest = PDF_DIR / meta["dest"]
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"  ⏭️  Skip (exists): {meta['dest']}")
        return (1, 0)
    print(f"  ⬇️  {meta['dest']}")
    if download_file(meta["url"], dest):
        print(f"  ✅ Saved ({dest.stat().st_size} bytes)")
        # PDF 也写一个简单旁车
        sidecar = dest.with_suffix(".pdf.license.md")
        sidecar.write_text(
            f"# {meta['title']}\n\n"
            f"| 字段 | 内容 |\n|------|------|\n"
            f"| 来源 | {meta['source_url']} |\n"
            f"| 作者 | {meta['author']} |\n"
            f"| 出版 | {meta['publisher']} |\n"
            f"| 许可 | {meta['license']} |\n"
            f"| 主题 | {meta['subject']} |\n",
            encoding="utf-8",
        )
        return (1, 0)
    return (0, 1)


# ------------------------------------------------------------------
# 主流程
# ------------------------------------------------------------------

def main():
    print("=" * 60)
    print("中观与唯识艺术专题 · 资源下载")
    print("=" * 60)

    stats = {"img_ok": 0, "img_fail": 0, "rest_ok": 0, "rest_fail": 0, "pdf_ok": 0, "pdf_fail": 0}

    # A 类：开放许可图片
    print("\n--- A 类：开放许可图片 (assets/images/) ---")
    for meta in OPEN_IMAGES:
        ok, fail = process_image(meta, IMG_DIR)
        stats["img_ok"] += ok
        stats["img_fail"] += fail
        time.sleep(0.5)

    # A 类补充：2026-06-22 深挖的核心作品补图
    print("\n--- A 类补充：核心作品补图（解决初稿缺图问题）---")
    for meta in OPEN_IMAGES_CORE:
        ok, fail = process_image(meta, IMG_DIR)
        stats["img_ok"] += ok
        stats["img_fail"] += fail
        time.sleep(0.8)

    # B 类：版权敏感图片
    print("\n--- B 类：版权敏感图片 (assets/images/_restricted/) ---")
    for meta in RESTRICTED_IMAGES:
        ok, fail = process_image(meta, RESTRICTED_DIR)
        stats["rest_ok"] += ok
        stats["rest_fail"] += fail
        time.sleep(0.5)

    # C 类：开放学术 PDF
    print("\n--- C 类：开放学术 PDF (assets/pdfs/) ---")
    for meta in OPEN_PDFS:
        ok, fail = process_pdf(meta)
        stats["pdf_ok"] += ok
        stats["pdf_fail"] += fail
        time.sleep(0.5)

    # 汇总
    print("\n" + "=" * 60)
    print("下载汇总：")
    print(f"  A 类开放图片：成功 {stats['img_ok']}，失败 {stats['img_fail']}")
    print(f"  B 类受限图片：成功 {stats['rest_ok']}，失败 {stats['rest_fail']}")
    print(f"  C 类学术 PDF：成功 {stats['pdf_ok']}，失败 {stats['pdf_fail']}")
    print("=" * 60)

    # 列出结果
    print("\n本地资源：")
    print(f"\nassets/images/ (11-Thematic-*) ：")
    for f in sorted(IMG_DIR.glob("11-Thematic-*")):
        print(f"  {f.name} ({f.stat().st_size} bytes)")
    print(f"\nassets/images/_restricted/ (11-Thematic-*) ：")
    for f in sorted(RESTRICTED_DIR.glob("11-Thematic-*")):
        print(f"  {f.name} ({f.stat().st_size} bytes)")
    print(f"\nassets/pdfs/ (11-Thematic-*) ：")
    for f in sorted(PDF_DIR.glob("11-Thematic-*")):
        print(f"  {f.name} ({f.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
