import { defineConfig } from 'astro/config';

export default defineConfig({
  output: 'static',
  site: 'https://panna-arts.github.io',
  base: '/panna-arts-database',
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
    },
  },
});
