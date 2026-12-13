import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const readerDir = path.dirname(fileURLToPath(import.meta.url));
const readerRoot = path.resolve(readerDir, '..');
const repoRoot = path.resolve(readerDir, '..', '..');
const outContentDir = path.join(readerRoot, 'public', 'content');

const EXCLUDE_DIRS = new Set(['.skills', 'scripts', 'node_modules', 'reader']);

function shouldExclude(name) {
  if (name.startsWith('.')) return true;
  return EXCLUDE_DIRS.has(name);
}

function stripMarkdown(md) {
  return md
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`[^`]*`/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/^#{1,6}\s+/gm, '')
    .replace(/^>\s?/gm, '')
    .replace(/[*_~]{1,3}/g, '')
    .replace(/^[-*+]\s+/gm, '')
    .replace(/^\|.*\|$/gm, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function walk(dir, relParts) {
  const entries = fs.readdirSync(dir, { withFileTypes: true })
    .filter((e) => !shouldExclude(e.name))
    .sort((a, b) => {
      // numeric-prefix sort (01-, 02-...) then locale
      const na = /^(\d+)-/.exec(a.name)?.[1];
      const nb = /^(\d+)-/.exec(b.name)?.[1];
      if (na && nb) return Number(na) - Number(nb);
      if (na) return -1;
      if (nb) return 1;
      return a.name.localeCompare(b.name, 'zh-Hans-CN');
    });

  const node = { name: relParts.length ? relParts[relParts.length - 1] : '', dirs: [], files: [] };
  for (const e of entries) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      const child = walk(full, [...relParts, e.name]);
      if (child.dirs.length || child.files.length) node.dirs.push(child);
    } else if (e.isFile() && e.name.toLowerCase().endsWith('.md')) {
      const rel = [...relParts, e.name].join('/');
      const text = fs.readFileSync(full, 'utf8');
      const h1 = /^#\s+(.+)$/m.exec(text)?.[1]?.trim() || e.name.replace(/\.md$/i, '');
      const dest = path.join(outContentDir, ...relParts, e.name);
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      fs.copyFileSync(full, dest);
      node.files.push({ path: rel, title: h1 });
      searchIndex.push({
        path: rel,
        title: h1,
        excerpt: stripMarkdown(text).slice(0, 300),
      });
    }
  }
  sortNode(node);
  return node;
}

// 同一目录内：README 第一（标注「模块概述」）→ 数字前缀文件 → 其他文件 → 子目录（同规则递归）
function sortNode(node) {
  const num = (p) => /^(\d+)-/.exec(p.split('/').pop())?.[1];
  node.files.sort((a, b) => {
    const ra = a.path.endsWith('README.md');
    const rb = b.path.endsWith('README.md');
    if (ra !== rb) return ra ? -1 : 1;
    const na = num(a.path);
    const nb = num(b.path);
    if (na && nb) return Number(na) - Number(nb);
    if (na) return -1;
    if (nb) return 1;
    return a.path.localeCompare(b.path, 'zh-Hans-CN');
  });
  for (const f of node.files) {
    if (f.path.endsWith('README.md')) f.label = '模块概述';
  }
  node.dirs.sort((a, b) => {
    const na = /^(\d+)-/.exec(a.name)?.[1];
    const nb = /^(\d+)-/.exec(b.name)?.[1];
    if (na && nb) return Number(na) - Number(nb);
    if (na) return -1;
    if (nb) return 1;
    return a.name.localeCompare(b.name, 'zh-Hans-CN');
  });
}

// 策展式顶级排序：快速上手 → 模块 01-07 → 附录 → 个人健康记录（默认折叠）
function curateRoot(root) {
  const quickOrder = ['快速上手指南.md', '平台期突破手册.md', 'README.md', '产品说明.md', '项目完整性评估.md'];
  const skipRootFiles = new Set(['AGENTS.md', '模板.md']);
  const rootFiles = new Map(root.files.map((f) => [f.path, f]));
  const quickFiles = [];
  for (const name of quickOrder) {
    const f = rootFiles.get(name);
    if (f) {
      if (name === 'README.md') f.label = '知识库总览';
      quickFiles.push(f);
      rootFiles.delete(name);
    }
  }
  for (const [p, f] of [...rootFiles.entries()].sort()) {
    if (!skipRootFiles.has(p)) quickFiles.push(f);
  }

  const moduleDirs = root.dirs.filter((d) => /^0[1-7]-/.test(d.name));
  const appendix = root.dirs.filter((d) => d.name === '附录');
  const personal = root.dirs.filter((d) => d.name === '健康' || d.name.startsWith('体检冲刺'));
  const others = root.dirs.filter(
    (d) => !moduleDirs.includes(d) && !appendix.includes(d) && !personal.includes(d)
  );

  const groups = [
    { name: '快速上手', label: '快速上手', dirs: [], files: quickFiles },
    ...moduleDirs,
    ...others,
    ...appendix,
  ];
  if (personal.length) {
    groups.push({ name: '个人健康记录', label: '个人健康记录', collapsed: true, dirs: personal, files: [] });
  }
  return { name: '', dirs: groups, files: [] };
}

function flattenOrder(node, out) {
  for (const f of node.files) out.push(f.path);
  for (const d of node.dirs) flattenOrder(d, out);
  return out;
}

const searchIndex = [];
fs.rmSync(outContentDir, { recursive: true, force: true });
fs.mkdirSync(outContentDir, { recursive: true });
const rawTree = walk(repoRoot, []);
const tree = curateRoot(rawTree);
const order = flattenOrder(tree, []);

fs.writeFileSync(
  path.join(readerRoot, 'public', 'manifest.json'),
  JSON.stringify({ tree, order, defaultFile: '快速上手指南.md' }, null, 2)
);
fs.writeFileSync(
  path.join(readerRoot, 'public', 'search-index.json'),
  JSON.stringify(searchIndex)
);
console.log(`copied ${searchIndex.length} markdown files`);
