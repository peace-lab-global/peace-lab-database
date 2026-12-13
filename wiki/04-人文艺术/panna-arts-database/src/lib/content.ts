import type { MarkdownInstance } from 'astro';

export interface DocFrontmatter {
  title?: string;
  category?: string;
  subcategory?: string;
  doc_type?: string;
  ref_schools?: string[];
  last_updated?: string;
  tags?: string[];
  [key: string]: any;
}

export interface DocEntry {
  id: string;
  slug: string;
  categoryId: string;
  subcategoryId: string;
  title: string;
  frontmatter: DocFrontmatter;
  Content: any;
}

// Import all markdown files via glob
const mdModules = import.meta.glob<MarkdownInstance<DocFrontmatter>>(
  '../content/**/*.md',
  { eager: true }
);

export const allDocs: DocEntry[] = [];

for (const [path, mod] of Object.entries(mdModules)) {
  // Skip non-md files and assets
  if (path.includes('/assets/')) continue;

  const match = path.match(/\.\.\/content\/([^/]+)\/([^/]+)\/(.+)\.md$/);
  if (!match) continue;

  const [, categoryId, subcategoryId, filename] = match;
  const slug = filename.replace(/\.md$/, '');

  const frontmatter = mod.frontmatter || {};
  const title = frontmatter.title || slug;

  allDocs.push({
    id: `${categoryId}/${subcategoryId}/${slug}`,
    slug,
    categoryId,
    subcategoryId,
    title,
    frontmatter,
    Content: mod.Content,
  });
}

export function getDocsBySubcategory(categoryId: string, subcategoryId: string): DocEntry[] {
  return allDocs
    .filter((d) => d.categoryId === categoryId && d.subcategoryId === subcategoryId)
    .sort((a, b) => {
      const order = ['专业介绍', '核心技法', '核心技法与表演训练', '核心技法与创作训练', '研究方法与学术写作', '技术基础与工具链', '教学方法与课程设计', '策展方法与展览实务', '核心训练方法', '构成与视觉语言', '空间建构与模型', '批判性阅读与写作', '图像分析与研究方法', '课程体系与学年规划', '核心理论与批判性思维', '实践项目与工作室', '毕业要求与职业发展'];
      const aIdx = order.findIndex((o) => a.title.includes(o));
      const bIdx = order.findIndex((o) => b.title.includes(o));
      if (aIdx !== -1 && bIdx !== -1) return aIdx - bIdx;
      if (aIdx !== -1) return -1;
      if (bIdx !== -1) return 1;
      return a.title.localeCompare(b.title, 'zh-CN');
    });
}

export function getDoc(categoryId: string, subcategoryId: string, slug: string): DocEntry | undefined {
  return allDocs.find(
    (d) => d.categoryId === categoryId && d.subcategoryId === subcategoryId && d.slug === slug
  );
}
