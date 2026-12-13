import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';
import { resolve } from 'path';
import { readdir, readFile, stat } from 'fs/promises';

const CONTENT_DIRS = [
  '00-Music-Fundamentals',
  '01-Sight-Singing-and-Ear-Training',
  '02-Music-Performance',
  '03-Composition-and-Music-Theory',
  '04-Musicology',
  '05-Music-Education',
  '06-Music-Technology',
  '07-Music-Industry-and-Management',
  '08-Conducting',
  '09-Music-Therapy',
  '10-Playlist',
  '11-Brainwave-Science',
  '14-Jazz-School',
  '15-Rock-School',
  'Appendix-A-Music-Institutions',
  '_meta',
  '_templates',
  '_assets',
];

async function* walkMarkdown(root: string, dir: string): AsyncGenerator<string> {
  const entries = await readdir(resolve(root, dir), { withFileTypes: true });
  for (const entry of entries) {
    const relativePath = dir ? `${dir}/${entry.name}` : entry.name;
    if (entry.isDirectory()) {
      // Skip hidden dirs, node_modules, web
      if (entry.name.startsWith('.') || entry.name === 'node_modules' || entry.name === 'web') {
        continue;
      }
      yield* walkMarkdown(root, relativePath);
    } else if (entry.isFile() && entry.name.endsWith('.md')) {
      yield relativePath;
    }
  }
}

const docs = defineCollection({
  loader: {
    name: 'docs-loader',
    async load(context) {
      const rootDir = resolve(process.cwd(), '..');
      
      for (const contentDir of CONTENT_DIRS) {
        try {
          const dirStat = await stat(resolve(rootDir, contentDir));
          if (!dirStat.isDirectory()) continue;
        } catch {
          continue;
        }
        
        for await (const filePath of walkMarkdown(rootDir, contentDir)) {
          const fullPath = resolve(rootDir, filePath);
          const content = await readFile(fullPath, 'utf-8');
          
          // Parse frontmatter manually
          let data: Record<string, unknown> = {};
          let body = content;
          
          if (content.startsWith('---')) {
            const end = content.indexOf('---', 3);
            if (end !== -1) {
              const frontmatter = content.slice(3, end).trim();
              body = content.slice(end + 3).trimStart();
              try {
                const { load } = await import('js-yaml');
                data = load(frontmatter) as Record<string, unknown> || {};
              } catch {
                // Invalid frontmatter, skip or use empty
                data = {};
              }
            }
          }
          
          const id = filePath.toLowerCase().replace(/_/g, '-');
          const relativePath = '../' + filePath;
          const parsedData = await context.parseData({ id, data, filePath: relativePath });
          context.store.set({ id, data: parsedData, body, filePath: relativePath });
        }
      }
      
      // Also include root-level INDEX.md and README.md
      for (const rootFile of ['INDEX.md', 'README.md']) {
        try {
          const fullPath = resolve(rootDir, rootFile);
          const content = await readFile(fullPath, 'utf-8');
          let data: Record<string, unknown> = {};
          let body = content;
          
          if (content.startsWith('---')) {
            const end = content.indexOf('---', 3);
            if (end !== -1) {
              const frontmatter = content.slice(3, end).trim();
              body = content.slice(end + 3).trimStart();
              try {
                const { load } = await import('js-yaml');
                data = load(frontmatter) as Record<string, unknown> || {};
              } catch {
                data = {};
              }
            }
          }
          
          context.store.set({ id: rootFile.toLowerCase().replace(/\.md$/, ''), data, body });
        } catch {
          // File may not exist
        }
      }
    }
  },
  schema: z.object({
    title: z.string().optional(),
    module: z.string().optional(),
    category: z.string().optional(),
    difficulty: z.string().optional(),
    tags: z.array(z.union([z.string(), z.number()])).optional(),
    related: z.array(z.string()).optional(),
    prerequisites: z.array(z.string()).optional(),
    last_updated: z.union([z.string(), z.date()]).optional(),
    subcategory: z.string().optional(),
    mood: z.string().optional(),
    duration: z.string().optional(),
    track_count: z.number().optional(),
    redirect: z.string().optional(),
  }),
});

export const collections = { docs };
