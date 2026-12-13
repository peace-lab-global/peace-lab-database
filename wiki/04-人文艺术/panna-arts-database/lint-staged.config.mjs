export default {
  // 只校验内容目录下的文档；README/CONTRIBUTING 等根级 .md 无 frontmatter 要求
  '[0-9][0-9]-*/**/*.md': 'node scripts/validate-frontmatter.mjs --staged',
};
