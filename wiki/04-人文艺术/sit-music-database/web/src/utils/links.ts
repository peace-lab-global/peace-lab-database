import { visit } from 'unist-util-visit';
import type { Plugin } from 'unified';
import type { Root, Element } from 'hast';
import { resolve, dirname, relative, join } from 'path';
import { slugifyFilePath } from './taxonomy';

/**
 * Rehype plugin to rewrite relative .md links to site routes.
 * 
 * Input:  [音程](./02-Intervals/intervals.md)
 * Output: <a href="/00-music-fundamentals/02-intervals/intervals">音程</a>
 */
export function rehypeRewriteLinks(currentFilePath: string): Plugin<[], Root> {
  return () => (tree: Root) => {
    visit(tree, 'element', (node: Element) => {
      if (node.tagName === 'a' && node.properties?.href) {
        const href = String(node.properties.href);
        
        // Only process relative .md links
        if (href.endsWith('.md') && !href.startsWith('http') && !href.startsWith('#')) {
          const currentDir = dirname(currentFilePath);
          let targetPath: string;
          
          if (href.startsWith('./') || href.startsWith('../')) {
            // Resolve relative to current file's directory
            targetPath = resolve(currentDir, href);
          } else {
            // Relative to content root
            targetPath = join(process.cwd(), 'src', 'content', 'docs', href);
          }
          
          // Convert absolute path back to content-relative path
          const contentRoot = resolve(process.cwd(), 'src', 'content', 'docs');
          let relativePath = relative(contentRoot, targetPath);
          
          // Remove leading ../ if any (shouldn't happen for valid links)
          if (relativePath.startsWith('..')) {
            relativePath = relativePath.replace(/^\.\.\//, '');
          }
          
          // Create slug
          const slug = slugifyFilePath(relativePath);
          node.properties.href = '/' + slug;
        }
      }
    });
  };
}
