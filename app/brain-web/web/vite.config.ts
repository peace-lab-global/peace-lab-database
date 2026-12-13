/// <reference types="vitest/config" />
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { fileURLToPath } from 'node:url'

// Base path is deployment-specific: GitHub Pages serves from /brain-database/
// (CI sets VITE_BASE=/brain-database/), Meoo CDN serves from the domain root.
// index.html script/link tags are rewritten automatically; manifest.json +
// og:url use hard-coded paths (see those files).
export default defineConfig({
  base: process.env.VITE_BASE ?? '/',
  plugins: [react(), tailwindcss()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
  test: {
    globals: true,
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
})
