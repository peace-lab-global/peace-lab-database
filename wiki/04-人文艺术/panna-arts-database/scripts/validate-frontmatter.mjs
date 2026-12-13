/**
 * Frontmatter schema validation using Zod.
 * Run: node scripts/validate-frontmatter.mjs          (validate all content docs)
 * Run: node scripts/validate-frontmatter.mjs --staged (validate only given file paths)
 * Exits non-zero if any document fails validation.
 */
import { z } from 'zod';
import { readdirSync, readFileSync } from 'node:fs';
import { join, resolve, relative } from 'node:path';
import matter from 'gray-matter';

const root = resolve(import.meta.dirname, '..');

const frontmatterSchema = z.object({
  title: z.string().min(1, 'title is required'),
  category: z.string().regex(/^\d{2}-[A-Za-z]+/, 'category must match pattern like "01-FineArts"'),
  subcategory: z.string().min(1, 'subcategory is required'),
  doc_type: z.string().min(1, 'doc_type is required'),
  ref_schools: z.array(z.string()).optional(),
  last_updated: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'last_updated must be ISO date (YYYY-MM-DD)').optional(),
  tags: z.array(z.string()).min(1, 'at least 1 tag required').max(10).optional(),
});

function findMarkdownFiles(dir) {
  const files = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const full = join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name.startsWith('.') || entry.name === 'node_modules' || entry.name === 'assets') continue;
      files.push(...findMarkdownFiles(full));
    } else if (entry.name.endsWith('.md')) {
      files.push(full);
    }
  }
  return files;
}

// Collect files to check: --staged mode uses explicit paths, otherwise scan content dirs.
const stagedMode = process.argv.includes('--staged');
let filesToCheck;
if (stagedMode) {
  filesToCheck = process.argv
    .slice(2)
    .filter((arg) => arg !== '--staged' && arg.endsWith('.md'))
    .map((arg) => resolve(root, arg));
} else {
  const contentDirs = readdirSync(root, { withFileTypes: true })
    .filter((d) => d.isDirectory() && /^\d{2}-/.test(d.name))
    .map((d) => join(root, d.name));
  filesToCheck = contentDirs.flatMap(findMarkdownFiles);
}

let errors = 0;
let warnings = 0;
let checked = 0;

for (const file of filesToCheck) {
  checked++;
  const rel = relative(root, file);
  try {
    const raw = readFileSync(file, 'utf-8');
    const { data } = matter(raw);

    if (Object.keys(data).length === 0) {
      console.error(`ERROR  ${rel}: missing frontmatter`);
      errors++;
      continue;
    }

    const result = frontmatterSchema.safeParse(data);
    if (!result.success) {
      for (const issue of result.error.issues) {
        console.error(`ERROR  ${rel}: ${issue.path.join('.')} — ${issue.message}`);
        errors++;
      }
    }

    if (!data.tags || data.tags.length === 0) {
      console.warn(`WARN   ${rel}: no tags defined`);
      warnings++;
    }
  } catch (e) {
    console.error(`ERROR  ${rel}: ${e.message}`);
    errors++;
  }
}

console.log(`\n[validate-frontmatter] Checked ${checked} files: ${errors} errors, ${warnings} warnings`);
process.exit(errors > 0 ? 1 : 0);
