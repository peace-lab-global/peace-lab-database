#!/usr/bin/env node
/* ============================================================================
 * build-library.mjs — 从内容库生成 console/films.js 与 console/docs.js
 * 只读生成器：读仓库根目录的内容门类，输出带 file 溯源字段的快照。可重复执行。
 * 用法：node scripts/build-library.mjs
 * 输出确定性：同一内容重复执行得到逐字节相同的结果（CI 会校验 diff）。
 * ============================================================================ */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const DB = path.resolve(here, "..");
const OUT = path.join(DB, "console");
const FILM_DIR = "11-片单";

if (!fs.existsSync(path.join(DB, FILM_DIR))) {
  console.error("找不到内容库：" + path.join(DB, FILM_DIR));
  process.exit(1);
}

/* ---------------------------------------------------------------- 工具 */
function walkMd(dir, base) {
  base = base || dir;
  let out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith(".") || e.name === "node_modules" || e.name === "scripts") continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out = out.concat(walkMd(p, base));
    else if (e.isFile() && e.name.endsWith(".md")) out.push(path.relative(base, p));
  }
  return out.sort();
}
function readMd(dir, f) { return fs.readFileSync(path.join(dir, f), "utf8"); }
function firstH1(md) {
  const m = md.match(/^#\s+(.+)$/m);
  return m ? m[1].trim() : "";
}
function excerpt(md, n = 220) {
  const body = md.replace(/^#\s+.+$/m, "").replace(/[#*|>\-\[\]`]/g, "").replace(/\s+/g, " ").trim();
  return body.slice(0, n);
}

/* ---------------------------------------------------------------- 片库解析 */
/* 文件格式：`# 《名》 *Eng* (year)` + `## 基本信息` 表 + `## 剧情简介` */
function parseFilm(relFile, md) {
  const file = relFile.replace(/\\/g, "/");
  const rel = FILM_DIR + "/" + file;
  const g = re => { const m = md.match(re); return m ? m[1].trim() : ""; };
  const row = k => g(new RegExp("\\|\\s*" + k + "\\s*\\|\\s*([^|]+)\\|", "i"));
  const h1 = firstH1(md);
  let zh = row("中文名").replace(/^《|》$/g, "") || (h1.match(/《(.+?)》/) || [])[1] || file.replace(/\.md$/, "");
  let en = row("英文名") || (h1.match(/\*(.+?)\*/) || [])[1] || "";
  let year = parseInt(row("年份")) || parseInt((h1.match(/\((\d{4})\)/) || [])[1]) || null;
  let director = row("导演");
  let country = row("国家/地区") || row("国家");
  let genre = row("类型").split(/[/、,，]/).map(s => s.trim()).filter(Boolean);
  let runtime = parseInt(row("片长")) || null;
  let douban = parseFloat(row("豆瓣评分")) || null;
  let imdb = parseFloat(row("IMDB评分")) || parseFloat(row("IMDb评分")) || null;
  let syn = "";
  const sm = md.match(/##\s*剧情简介\s*([\s\S]*?)(?=\n##\s|\s*$)/);
  if (sm) syn = sm[1].replace(/[#*>`]/g, "").replace(/\s+/g, " ").trim().slice(0, 300);
  return { id: file.replace(/\.md$/, ""), file: rel, t: zh, en, y: year, d: director, c: country, g: genre, rt: runtime, db: douban, im: imdb, s: syn };
}

function buildFilms() {
  const dir = path.join(DB, FILM_DIR);
  /* 只取 11-片单 顶层的电影卡；README 索引、数据报告与推荐清单不是影片条目 */
  const files = fs.readdirSync(dir, { withFileTypes: true })
    .filter(e => e.isFile() && e.name.endsWith(".md") && e.name !== "README.md")
    .map(e => e.name).sort();
  const list = files.map(f => parseFilm(f, readMd(dir, f)));
  const years = list.filter(x => x.y).map(x => x.y);
  const stats = {
    total: list.length,
    withYear: years.length,
    yMin: Math.min(...years), yMax: Math.max(...years),
    countries: {}, genres: {}, decades: {}
  };
  list.forEach(f => {
    if (f.c) stats.countries[f.c] = (stats.countries[f.c] || 0) + 1;
    f.g.forEach(g => { stats.genres[g] = (stats.genres[g] || 0) + 1; });
    if (f.y) { const dec = Math.floor(f.y / 10) * 10 + "s"; stats.decades[dec] = (stats.decades[dec] || 0) + 1; }
  });
  return { list, stats };
}

/* ---------------------------------------------------------------- 知识库 */
/* id 保持旧快照的英文 slug，保证 #/docs/<id> 路由稳定；dir 指向仓库里的中文目录。 */
/* 00-09 与 12、15-20 为工艺与理论核心，全量内嵌正文；10/13/14 为巨型库，仅索引。 */
const CATS = [
  { id: "00-film-fundamentals", dir: "00-电影基础", name: "电影基础", en: "Fundamentals", full: true },
  { id: "01-directing", dir: "01-导演", name: "导演", en: "Directing", full: true },
  { id: "02-screenwriting", dir: "02-编剧", name: "编剧", en: "Screenwriting", full: true },
  { id: "03-cinematography", dir: "03-摄影", name: "摄影", en: "Cinematography", full: true },
  { id: "04-editing", dir: "04-剪辑", name: "剪辑", en: "Editing", full: true },
  { id: "05-sound-design", dir: "05-声音设计", name: "声音设计", en: "Sound Design", full: true },
  { id: "06-production-design", dir: "06-美术", name: "美术设计", en: "Production Design", full: true },
  { id: "07-acting", dir: "07-表演", name: "表演", en: "Acting", full: true },
  { id: "08-producing", dir: "08-制片", name: "制片", en: "Producing", full: true },
  { id: "09-visual-effects", dir: "09-特效", name: "视觉特效", en: "VFX", full: true },
  { id: "10-film-criticism", dir: "10-影评", name: "影评精选", en: "Criticism", full: false },
  { id: "12-appendix", dir: "12-附录", name: "附录", en: "Appendix", full: true },
  { id: "13-video-essays", dir: "13-视频解说", name: "视频论文", en: "Video Essays", full: false },
  { id: "14-special-topics", dir: "14-专题", name: "专题研究", en: "Special Topics", full: false },
  { id: "15-film-music", dir: "15-电影音乐", name: "电影音乐", en: "Film Music", full: true },
  { id: "16-animation", dir: "16-动画", name: "动画", en: "Animation", full: true },
  { id: "17-documentary", dir: "17-纪录片", name: "纪录片", en: "Documentary", full: true },
  { id: "18-world-cinema", dir: "18-世界电影", name: "世界电影", en: "World Cinema", full: true },
  { id: "19-distribution", dir: "19-发行", name: "发行", en: "Distribution", full: true },
  { id: "20-film-theory", dir: "20-电影理论", name: "电影理论", en: "Theory", full: true }
];
const MAX_DOC = 60 * 1024; /* 单文件内嵌上限 */

function buildDocs() {
  const cats = [];
  for (const cat of CATS) {
    const dir = path.join(DB, cat.dir);
    if (!fs.existsSync(dir)) { console.error("缺少门类目录：" + cat.dir); process.exit(1); }
    const files = walkMd(dir);
    const items = files.map(f => {
      const md = readMd(dir, f);
      const it = {
        id: cat.id.slice(0, 2) + "/" + f.replace(/\.md$/, "").replace(/\\/g, "/"),
        file: cat.dir + "/" + f.replace(/\\/g, "/"),
        t: firstH1(md) || f.replace(/\.md$/, "").replace(/[-_]/g, " "),
        x: excerpt(md),
        n: md.length
      };
      if (cat.full && md.length <= MAX_DOC) it.c = md;
      else if (cat.full) { it.c = md.slice(0, MAX_DOC) + "\n\n> （截断，全文见源文件）"; }
      return it;
    });
    cats.push({ id: cat.id, dir: cat.dir, name: cat.name, en: cat.en, full: cat.full, list: items });
  }
  return { cats };
}

/* ---------------------------------------------------------------- 输出 */
function emit(file, head, body) {
  const src = "/* 由 scripts/build-library.mjs 生成，勿手改。重跑生成器即可更新。 */\n" +
    head + "\n" + body + "\n";
  fs.writeFileSync(path.join(OUT, file), src);
  console.log(file, (src.length / 1024).toFixed(0) + "KB");
}

const films = buildFilms();
emit("films.js", "/* Cinelume 片库快照，源：" + FILM_DIR + "（" + films.stats.total + " 部），每条 file 字段可回溯 */",
  "var FILMS = " + JSON.stringify(films).replace(/</g, "\\u003c") + ";");

const docs = buildDocs();
emit("docs.js", "/* Cinelume 知识库快照，源：内容库门类目录；full=true 的门类内嵌正文，其余仅索引 */",
  "var DOCS = " + JSON.stringify(docs).replace(/</g, "\\u003c") + ";");

console.log("完成：", films.stats.total, "部影片，", docs.cats.reduce((a, c) => a + c.list.length, 0), "篇知识库文档（", docs.cats.filter(c => c.full).length, "门类全量内嵌）");