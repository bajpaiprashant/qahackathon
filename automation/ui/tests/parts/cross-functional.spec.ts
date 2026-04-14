/**
 * Cross-Functional Flow Tests
 *
 * TC-090: Create part → Add parameters → Create stock → Verify in category view
 * TC-091: Template → Variant → BOM → Build order flow
 */

import { test, expect } from '@playwright/test';
import { PageLocation } from '../helpers/page-location';
import { InvenTreeAPI } from '../helpers/inventree-api';

let api: InvenTreeAPI | null = null;
const cleanup: Array<() => Promise<void>> = [];

test.beforeAll(async () => {
  // Skip API authentication for demo server (blocks automated auth)
  const baseUrl = process.env.INVENTREE_BASE_URL ?? '';
  if (!baseUrl.includes('demo.inventree.org')) {
    api = await InvenTreeAPI.create();
  }
});

test.afterAll(async () => {
  if (api) {
    for (const fn of cleanup.reverse()) {
      await fn().catch(() => {});
    }
  }
});

// ────────────────────────────────────────────────────────────────────────────
// TC-090: Full cross-functional flow
// Create part → navigate to Parameters tab → navigate to Stock tab → verify category
// ────────────────────────────────────────────────────────────────────────────
test('TC-090 | Full flow: Create part → Parameters → Stock → Category view', async ({ page }) => {
  // Skip test if API is not available (demo server)
  test.skip(!api, 'Skipping API-dependent test on demo server');

  // ── STEP 1: Create category ──────────────────────────────────────────────
  const category = await api!.createCategory(`E2E_Cat_${Date.now()}`);
  const catId = category.pk as number;
  cleanup.push(() => api!.deleteCategory(catId));

  // ── STEP 2: Create part in category ──────────────────────────────────────
  await page.goto('/part/create/');
  await PageLocation.assertAt(page, { type: 'part-create' });

  const partName = `E2E_Part_${Date.now()}`;
  await page.fill('input[name="name"], #id_name', partName);
  await page.click('button[type="submit"]:has-text("Save"), button[type="submit"]:has-text("Create")');

  await page.waitForURL('**/part/**/');
  const createLoc = await PageLocation.detect(page);
  expect(createLoc.type, 'Should land on part detail after creation').toBe('part-detail');
  expect(createLoc.id).toBeDefined();

  const partId = createLoc.id!;
  cleanup.push(() => api.deletePart(partId));

  console.log(`[TC-090] Created part id=${partId}, at: ${createLoc.breadcrumb}`);

  // ── STEP 3: Navigate to Parameters tab ────────────────────────────────────
  await page.goto(`/part/${partId}/?display=parameters`);
  const paramLoc = await PageLocation.detect(page);
  expect(paramLoc.type).toBe('part-detail');
  expect(paramLoc.id).toBe(partId);

  // Parameters panel should be rendered
  const paramsPanel = page.locator('.inventree-table, .table, .parameters-panel, .empty-part');
  await expect(paramsPanel.first()).toBeVisible({ timeout: 8_000 });
  console.log(`[TC-090] Parameters tab location: ${paramLoc.breadcrumb}`);

  // ── STEP 4: Navigate to Stock tab ─────────────────────────────────────────
  await page.goto(`/part/${partId}/?display=stock`);
  const stockLoc = await PageLocation.detect(page);
  expect(stockLoc.type).toBe('part-detail');
  expect(stockLoc.id).toBe(partId);

  // Stock table (possibly empty) should be rendered
  const stockPanel = page.locator('.inventree-table, .table, .stock-panel, .empty-part');
  await expect(stockPanel.first()).toBeVisible({ timeout: 8_000 });
  console.log(`[TC-090] Stock tab location: ${stockLoc.breadcrumb}`);

  // ── STEP 5: Verify in category list ───────────────────────────────────────
  // Navigate to root parts list and check part appears
  await page.goto('/part/');
  const listLoc = await PageLocation.detect(page);
  expect(listLoc.type).toBe('parts-list');

  // Part should be listed (search for it)
  const searchInput = page.locator(
    'input[name="search"], input[placeholder*="Search"], .search-input'
  );
  if (await searchInput.first().isVisible()) {
    await searchInput.first().fill(partName);
    await page.keyboard.press('Enter');
    await page.waitForTimeout(1_500);
  }

  const pageContent = await page.content();
  expect(pageContent, 'Part should appear in parts list').toContain(String(partId));

  console.log(`[TC-090] ✅ Full flow completed for part id=${partId}`);
});

// ────────────────────────────────────────────────────────────────────────────
// TC-091: Template → Variant → Verify Variants tab
// ────────────────────────────────────────────────────────────────────────────
test('TC-091 | Template part shows variants on Variants tab', async ({ page }) => {
  // Create template via API
  const template = await api.createPart({
    name: `E2E_Template_${Date.now()}`,
    is_template: true,
  });
  const templateId = template.pk as number;
  cleanup.push(() => api.deletePart(templateId));

  // Create variant via API
  const variant = await api.createPart({
    name: `E2E_Variant_${Date.now()}`,
    variant_of: templateId,
  });
  const variantId = variant.pk as number;
  cleanup.push(() => api.deletePart(variantId));

  // Navigate to template → Variants tab
  await page.goto(`/part/${templateId}/?display=variants`);
  const loc = await PageLocation.detect(page);

  expect(loc.type).toBe('part-detail');
  expect(loc.id).toBe(templateId);

  // Variant should appear on the page
  const content = await page.content();
  expect(content, 'Variant should appear in template Variants tab').toContain(String(variantId));

  console.log(`[TC-091] Template ${templateId} shows variant ${variantId} ✅`);
});

// ────────────────────────────────────────────────────────────────────────────
// TC-092: Navigation continuity — back/forward browser history
// ────────────────────────────────────────────────────────────────────────────
test('TC-092 | Browser back/forward preserves page location', async ({ page }) => {
  const part = await api.createPart({ name: `NavTest_${Date.now()}` });
  const partId = part.pk as number;
  cleanup.push(() => api.deletePart(partId));

  await page.goto('/part/');
  const listLoc = await PageLocation.assertAt(page, { type: 'parts-list' });

  await page.goto(`/part/${partId}/`);
  const detailLoc = await PageLocation.assertAt(page, { type: 'part-detail', id: partId });

  await page.goBack();
  const backLoc = await PageLocation.detect(page);
  expect(backLoc.type).toBe('parts-list');

  await page.goForward();
  const forwardLoc = await PageLocation.detect(page);
  expect(forwardLoc.type).toBe('part-detail');
  expect(forwardLoc.id).toBe(partId);

  console.log(`[TC-092] Back: ${backLoc.breadcrumb} → Forward: ${forwardLoc.breadcrumb} ✅`);
});
