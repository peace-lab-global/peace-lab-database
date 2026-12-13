import { test, expect } from '@playwright/test'

test.describe('Brain DB Smoke Tests', () => {
  test.beforeEach(async ({ page }) => {
    // The app defaults to Chinese (DEFAULT_SETTINGS.language = 'zh'); pin English
    // so title/placeholder regexes below match regardless of the default locale.
    // Keys mirror STORAGE_KEYS in src/constants.ts.
    await page.addInitScript(() => {
      localStorage.setItem('braindb-settings', JSON.stringify({ language: 'en' }))
      // Seed a map whose content differs from 'New Idea' so the empty-state
      // overlay (pointer-events-auto) does not cover the root node.
      localStorage.setItem('braindb-mindmap', JSON.stringify({
        id: 'e2e-root',
        content: 'Root',
        children: [],
      }))
    })
    await page.goto('/')
  })

  test('app loads and shows the mind map canvas', async ({ page }) => {
    await expect(page.locator('.markmap')).toBeVisible()
  })

  test('toolbar is visible with key buttons', async ({ page }) => {
    // .first() targets the desktop toolbar; a hidden mobile copy of each button
    // also exists in the DOM and would trip strict-mode matching.
    await expect(page.getByTitle(/undo/i).first()).toBeVisible()
    await expect(page.getByTitle(/redo/i).first()).toBeVisible()
    await expect(page.getByTitle(/add child/i).first()).toBeVisible()
  })

  test('can add a child node to root', async ({ page }) => {
    // Select the root node via its injected data-node-id instead of fixed SVG
    // coordinates (markmap node ids are injected async in useMarkmap.tsx).
    const rootNode = page.locator('g.markmap-node[data-node-id]').first()
    await rootNode.click()
    await page.getByTitle(/add child/i).first().click()
    await expect(page.locator('.markmap-node')).toHaveCount(2)
  })

  test('settings dialog opens and closes', async ({ page }) => {
    await page.getByTitle(/settings/i).first().click()
    await expect(page.getByRole('dialog')).toBeVisible()
    await page.getByLabel(/close settings/i).click()
    await expect(page.getByRole('dialog')).not.toBeVisible()
  })

  test('search panel opens and closes', async ({ page }) => {
    // The app boots into the BrainPedia overlay (mind map stays mounted below
    // it); switch to Mind Map mode so only the mind-map search input exists.
    await page.getByRole('button', { name: 'Mind Map' }).click()
    await page.getByTitle(/search/i).first().click()
    const searchInput = page.getByPlaceholder('Search nodes...')
    await expect(searchInput).toBeVisible()
    await page.keyboard.press('Escape')
    await expect(searchInput).not.toBeVisible()
  })
})
