import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  output: 'static',
  site: 'https://sit-music.github.io',
  vite: {
    plugins: [tailwindcss()],
  },
  markdown: {
    rehypePlugins: [],
    remarkPlugins: [],
  },
});
