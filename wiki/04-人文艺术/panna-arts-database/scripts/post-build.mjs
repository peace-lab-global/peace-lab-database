import fs from 'fs';
import path from 'path';
import { execSync } from 'child_process';

const rootDir = new URL('../', import.meta.url).pathname;
const distDir = new URL('../dist/', import.meta.url).pathname;
const assetsDir = path.join(rootDir, 'assets');

function findHtmlFiles(dir, files = []) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      findHtmlFiles(fullPath, files);
    } else if (entry.name.endsWith('.html')) {
      files.push(fullPath);
    }
  }
  return files;
}

function fixImagePaths(content, htmlFilePath) {
  // Replace markdown image syntax with HTML img tags
  // Pattern: ![alt](path){ attrs } or ![alt](path)
  return content.replace(
    /!\[([^\]]*)\]\(([^)]+)\)(?:\{([^}]*)\})?/g,
    (match, alt, src, attrs) => {
      // Calculate relative path from HTML file to dist root
      const relativeToRoot = path.relative(path.dirname(htmlFilePath), distDir);
      const prefix = relativeToRoot === '' ? '' : relativeToRoot + '/';

      // Fix asset paths
      let fixedSrc = src;
      if (src.startsWith('../../assets/')) {
        fixedSrc = prefix + src.replace(/^\.\.\/\.\.\//, '');
      } else if (src.startsWith('../assets/')) {
        fixedSrc = prefix + src.replace(/^\.\.\//, '');
      } else if (src.startsWith('assets/')) {
        fixedSrc = prefix + src;
      }

      const attrString = attrs ? ' ' + attrs.trim() : '';
      return `<img src="${fixedSrc}" alt="${alt}"${attrString} loading="lazy" decoding="async" />`;
    }
  );
}

// ------------------------------------------------------------------
// Step 1: Fix markdown image syntax in generated HTML
// ------------------------------------------------------------------
const htmlFiles = findHtmlFiles(distDir);
let fixedCount = 0;

for (const file of htmlFiles) {
  const content = fs.readFileSync(file, 'utf-8');
  if (content.includes('![')) {
    const fixed = fixImagePaths(content, file);
    fs.writeFileSync(file, fixed, 'utf-8');
    fixedCount++;
  }
}

console.log(`Fixed images in ${fixedCount} HTML files`);

// ------------------------------------------------------------------
// Step 2: Copy assets/ to dist/assets/, EXCLUDING _restricted/
// (copyright-restricted resources must not reach the public site)
// ------------------------------------------------------------------
function copyDirFiltered(src, dest, skipNames = new Set()) {
  if (!fs.existsSync(src)) return 0;
  fs.mkdirSync(dest, { recursive: true });
  let copied = 0;
  const entries = fs.readdirSync(src, { withFileTypes: true });
  for (const entry of entries) {
    if (skipNames.has(entry.name)) continue;
    const s = path.join(src, entry.name);
    const d = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copied += copyDirFiltered(s, d, skipNames);
    } else {
      fs.copyFileSync(s, d);
      copied++;
    }
  }
  return copied;
}

// 以下目录是本地归档/受限资源，不应进入公开构建产物：
// - _restricted/  : 版权敏感资源（博物馆藏品图，仅本地参考）
// - _originals/   : 压缩前的原图归档（体积大，缩略图已替代）
const EXCLUDED_DIR_NAMES = new Set(['_restricted', '_originals']);

const copiedAssets = copyDirFiltered(assetsDir, path.join(distDir, 'assets'), EXCLUDED_DIR_NAMES);
console.log(`Copied ${copiedAssets} asset files to dist/assets/ (excluded _restricted/, _originals/)`);

// ------------------------------------------------------------------
// Step 3: Run Pagefind for client-side search
// ------------------------------------------------------------------
try {
  execSync('npx pagefind --site dist', { stdio: 'inherit', cwd: rootDir });
} catch (e) {
  console.error('Pagefind failed:', e.message);
}
