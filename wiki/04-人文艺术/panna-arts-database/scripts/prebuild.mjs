/**
 * Prebuild script: copies content directories into src/content/
 * Replaces fragile symlinks with real directories for cross-platform compatibility.
 */
import { cpSync, rmSync, mkdirSync, existsSync, readdirSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';

const root = resolve(import.meta.dirname, '..');
const contentDir = join(root, 'src', 'content');

const contentDirs = readdirSync(root, { withFileTypes: true })
  .filter((d) => d.isDirectory() && /^\d{2}-/.test(d.name))
  .map((d) => d.name);

if (existsSync(contentDir)) {
  rmSync(contentDir, { recursive: true, force: true });
}
mkdirSync(contentDir, { recursive: true });

for (const dir of contentDirs) {
  cpSync(join(root, dir), join(contentDir, dir), { recursive: true });
}

// Copy assets/ as well so that relative image paths (../../assets/...) in
// markdown resolve inside src/content/. Restricted/original archives are
// excluded, mirroring the post-build public-output policy.
const EXCLUDED_ASSET_DIRS = new Set(['_restricted', '_originals']);
cpSync(join(root, 'assets'), join(contentDir, 'assets'), {
  recursive: true,
  filter: (src) => !EXCLUDED_ASSET_DIRS.has(basename(src)),
});

console.log(`[prebuild] Copied ${contentDirs.length} content directories + assets/ into src/content/`);
