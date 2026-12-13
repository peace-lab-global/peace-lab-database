import yaml from 'js-yaml';
import { readFileSync } from 'fs';
import { resolve } from 'path';

export interface TaxonomyNode {
  id: string;
  name_zh: string;
  name_en: string;
  description?: string;
  difficulty_base?: string;
  prerequisite?: string[];
  file?: string;
  tags?: string[];
  type?: string;
  children?: TaxonomyNode[];
}

export interface TaxonomyData {
  version: string;
  last_updated: string;
  taxonomy: TaxonomyNode[];
}

const TAXONOMY_PATH = resolve(process.cwd(), '..', '_meta', 'taxonomy.yaml');

export function loadTaxonomy(): TaxonomyData {
  const content = readFileSync(TAXONOMY_PATH, 'utf-8');
  return yaml.load(content) as TaxonomyData;
}

export function getAllModules(taxonomy: TaxonomyNode[]): TaxonomyNode[] {
  return taxonomy.filter(node => !node.type || node.type !== 'hidden');
}

export function findModuleById(taxonomy: TaxonomyNode[], id: string): TaxonomyNode | undefined {
  for (const node of taxonomy) {
    if (node.id === id) return node;
    if (node.children) {
      const found = findModuleById(node.children, id);
      if (found) return found;
    }
  }
  return undefined;
}

export function getAllArticles(node: TaxonomyNode): Array<{ id: string; name_zh: string; name_en: string; file?: string; tags?: string[] }> {
  const articles: Array<{ id: string; name_zh: string; name_en: string; file?: string; tags?: string[] }> = [];
  
  if (node.file) {
    articles.push({
      id: node.id,
      name_zh: node.name_zh,
      name_en: node.name_en,
      file: node.file,
      tags: node.tags,
    });
  }
  
  if (node.children) {
    for (const child of node.children) {
      articles.push(...getAllArticles(child));
    }
  }
  
  return articles;
}

export function getModuleIdFromPath(filePath: string): string {
  // Extract module ID from file path like "00-Music-Fundamentals/01-Notation/..."
  const match = filePath.match(/^(\d+|[a-z]+-[a-z])/);
  return match ? match[1] : '';
}

export function slugifyFilePath(filePath: string): string {
  // Convert "00-Music-Fundamentals/01-Notation/notation-systems.md" to "00-music-fundamentals/01-notation/notation-systems"
  return filePath
    .replace(/\.md$/, '')
    .toLowerCase()
    .replace(/_/g, '-')
    .replace(/\s+/g, '-');
}

export function getModuleSlug(moduleId: string, taxonomy: TaxonomyNode[]): string {
  const module = findModuleById(taxonomy, moduleId);
  if (!module) return moduleId.toLowerCase();
  return `${module.id}-${module.name_en.toLowerCase().replace(/\s+/g, '-').replace(/[^a-z0-9-]/g, '')}`;
}

export function getTopLevelModuleId(filePath: string): string {
  const parts = filePath.split('/');
  const firstPart = parts[0];
  const match = firstPart.match(/^(\d+|[a-z]+-[a-z]+)/i);
  return match ? match[1].toLowerCase() : '';
}
