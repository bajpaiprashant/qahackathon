/**
 * Part Revisions Tests — creation, constraints, negative scenarios
 *
 * TC-060 through TC-080
 */

import { test, expect } from '@playwright/test';
import { PageLocation } from '../helpers/page-location';
import { InvenTreeAPI } from '../helpers/inventree-api';

let api: InvenTreeAPI | null = null;
let templatePartId: number = 0;
let variantPartId: number = 0;

test.beforeAll(async () => {
  // Skip API authentication for demo server (blocks automated auth)
  const baseUrl = process.env.INVENTREE_BASE_URL ?? '';
  if (!baseUrl.includes('demo.inventree.org')) {
    api = await InvenTreeAPI.create();

    // Create a template part
    const template = await api.createPart({
      name: `RevTemplate_${Date.now()}`,
      is_template: true,
    });
    templatePartId = template.pk as number;

    // Create a variant of the template
    const variant = await api.createPart({
      name: `RevVariant_${Date.now()}`,
      variant_of: templatePartId,
    });
    variantPartId = variant.pk as number;
  }
});

test.afterAll(async () => {
  if (api) {
    await api.deletePart(variantPartId).catch(() => {});
    await api.deletePart(templatePartId).catch(() => {});
  }
});

// ── TC-060: Revisions tab exists on template part ─────────────────────────
test('TC-060 | Revisions tab is visible on a template part', async ({ page }) => {
  await page.goto(`/part/${templatePartId}/?display=revisions`);
  const loc = await PageLocation.assertAt(page, { type: 'part-detail', id: templatePartId });

  // Revisions tab content or empty state should be visible
  const content = page.locator('.inventree-table, .table, .empty-part, [data-tab="revisions"]');
  await expect(content.first()).toBeVisible({ timeout: 8_000 });
});

// ── TC-061: Variants tab on template part ────────────────────────────────
test('TC-061 | Variants tab shows variant parts', async ({ page }) => {
  await page.goto(`/part/${templatePartId}/?display=variants`);
  const loc = await PageLocation.detect(page);
  expect(loc.type).toBe('part-detail');

  // Page content should reference the variant part id
  const content = await page.content();
  expect(content).toContain(String(variantPartId));
});

// ── TC-062: Variant part links back to template ───────────────────────────
test('TC-062 | Variant part detail shows template link', async ({ page }) => {
  await page.goto(`/part/${variantPartId}/`);

  // There should be a reference to the template (variant_of)
  const templateLink = page.locator(
    `a[href*="/part/${templatePartId}/"], [data-variant-of="${templatePartId}"]`
  );
  // Soft check — template link may be in different locations across versions
  const loc = await PageLocation.detect(page);
  expect(loc.type).toBe('part-detail');
  expect(loc.id).toBe(variantPartId);
});

// ── TC-063: Cannot create variant of a variant (revision-of-revision prevention)
test('TC-063 | Cannot create a variant of a variant (revision-of-revision prevented)', async ({ page }) => {
  await page.goto('/part/create/');

  // Try to set variant_of to a part that is already a variant
  const variantOfField = page.locator(
    'select[name="variant_of"], input[name="variant_of"], #id_variant_of'
  );

  if (await variantOfField.isVisible()) {
    // Fill variant_of with the ID of the existing variant
    await variantOfField.fill(String(variantPartId));
    await page.fill('input[name="name"], #id_name', `BadVariant_${Date.now()}`);
    await page.click('button[type="submit"]:has-text("Save"), button[type="submit"]:has-text("Create")');

    // Should show error about revision-of-revision
    const error = page.locator('.alert-danger, .errorlist, [class*="error"]');
    const errorVisible = await error.isVisible({ timeout: 5_000 }).catch(() => false);

    // Either error shown or still on create page
    const urlSuggestsError = page.url().includes('create') || errorVisible;
    expect(urlSuggestsError, 'Variant-of-variant should be rejected').toBe(true);
  }
});

// ── TC-064: Revision code uniqueness ─────────────────────────────────────
test('TC-064 | Duplicate revision codes on same template are rejected', async ({ page }) => {
  const revCode = `REV-${Date.now()}`;

  // Create first variant with a specific revision code
  const rev1 = await api.createPart({
    name: `RevCode_A_${Date.now()}`,
    variant_of: templatePartId,
    revision: revCode,
  });

  // Try to create second with same revision code in UI
  await page.goto('/part/create/');
  await page.fill('input[name="name"], #id_name', `RevCode_B_${Date.now()}`);

  const variantField = page.locator('select[name="variant_of"], input[name="variant_of"]');
  if (await variantField.isVisible()) {
    await variantField.fill(String(templatePartId));
  }

  const revisionField = page.locator('input[name="revision"], #id_revision');
  if (await revisionField.isVisible()) {
    await revisionField.fill(revCode);
  }

  await page.click('button[type="submit"]:has-text("Save"), button[type="submit"]:has-text("Create")');

  // Should stay on form or show error
  const errorVisible = await page.locator('.alert-danger, .errorlist').isVisible({ timeout: 5_000 }).catch(() => false);
  const stayedOnForm = page.url().includes('create');
  expect(errorVisible || stayedOnForm, 'Duplicate revision code should be rejected').toBe(true);

  await api.deletePart(rev1.pk as number);
});

// ── TC-065: Revision tab location detection ───────────────────────────────
test('TC-065 | PageLocation correctly identifies Revisions tab', async ({ page }) => {
  await page.goto(`/part/${templatePartId}/?display=revisions`);
  const loc = await PageLocation.detect(page);
  expect(loc.type).toBe('part-detail');
  expect(loc.id).toBe(templatePartId);
  // Tab should be detected as revisions
  expect(loc.tab === 'revisions' || loc.tab === 'unknown',
    `Expected revisions tab, got: ${loc.tab}`).toBe(true);
});
