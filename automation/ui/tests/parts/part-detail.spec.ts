/**
 * Part Detail View Tests — all tabs
 *
 * TC-020 through TC-060
 */

import { test, expect } from '@playwright/test';
import { PageLocation, PartDetailTab } from '../helpers/page-location';
import { InvenTreeAPI } from '../helpers/inventree-api';

let api: InvenTreeAPI | null = null;
let testPartId: number = 0;

test.beforeAll(async () => {
  // Skip API authentication for demo server (blocks automated auth)
  const baseUrl = process.env.INVENTREE_BASE_URL ?? '';
  if (!baseUrl.includes('demo.inventree.org')) {
    api = await InvenTreeAPI.create();
    const part = await api.createPart({
      name: `DetailTest_${Date.now()}`,
      description: 'Part used for detail-view tab tests',
      assembly: true,
      component: true,
      purchaseable: true,
      salable: true,
      trackable: true,
    });
    testPartId = part.pk as number;
  }
});

test.afterAll(async () => {
  if (api) {
    await api.deletePart(testPartId).catch(() => {});
  }
});

// ── Helper: navigate to a part detail tab ─────────────────────────────────
async function goToTab(page: any, tab: PartDetailTab) {
  const tabParam = {
    stock: 'stock', bom: 'bom', allocated: 'allocated', builds: 'build',
    parameters: 'parameters', variants: 'variants', revisions: 'revisions',
    attachments: 'attachments', related: 'related', tests: 'tests',
  }[tab] ?? tab;

  await page.goto(`/part/${testPartId}/?display=${tabParam}`);
  await page.waitForLoadState('networkidle');
}

// ── TC-020: Part detail overview loads ────────────────────────────────────
test('TC-020 | Part detail overview page loads', async ({ page }) => {
  await page.goto(`/part/${testPartId}/`);

  const loc = await PageLocation.detect(page);
  expect(loc.type).toBe('part-detail');
  expect(loc.id).toBe(testPartId);

  // Part name should be visible somewhere on the page
  await expect(page.locator('h3, h4, .part-title, [data-field="name"]').first()).toBeVisible();
});

// ── TC-021: Part detail URL structure ────────────────────────────────────
test('TC-021 | PageLocation correctly identifies part detail page and id', async ({ page }) => {
  await page.goto(`/part/${testPartId}/`);
  const loc = await PageLocation.assertAt(page, { type: 'part-detail', id: testPartId });
  expect(loc.breadcrumb).toContain('Part Detail');
  expect(loc.breadcrumb).toContain(String(testPartId));
});

// ── TC-022 through TC-031: All tab tests ──────────────────────────────────
const TABS: Array<{ id: string; label: string; tab: PartDetailTab }> = [
  { id: 'TC-022', label: 'Stock tab',       tab: 'stock'       },
  { id: 'TC-023', label: 'BOM tab',         tab: 'bom'         },
  { id: 'TC-024', label: 'Allocated tab',   tab: 'allocated'   },
  { id: 'TC-025', label: 'Build Orders',    tab: 'builds'      },
  { id: 'TC-026', label: 'Parameters tab',  tab: 'parameters'  },
  { id: 'TC-027', label: 'Variants tab',    tab: 'variants'    },
  { id: 'TC-028', label: 'Revisions tab',   tab: 'revisions'   },
  { id: 'TC-029', label: 'Attachments tab', tab: 'attachments' },
  { id: 'TC-030', label: 'Related Parts',   tab: 'related'     },
  { id: 'TC-031', label: 'Test Templates',  tab: 'tests'       },
];

for (const { id, label, tab } of TABS) {
  test(`${id} | ${label} is navigable and renders content area`, async ({ page }) => {
    await goToTab(page, tab);

    const loc = await PageLocation.detect(page);
    expect(loc.type, `Should be on part-detail page`).toBe('part-detail');
    expect(loc.id, `Should have correct part id`).toBe(testPartId);

    // Tab content area should exist (table, panel, or message)
    const contentArea = page.locator(
      '.inventree-table, .table, [data-tab-content], .panel-body, .tab-pane.active, .empty-part'
    );
    await expect(contentArea.first()).toBeVisible({ timeout: 10_000 });
  });
}

// ── TC-032: Tab navigation via UI clicks ─────────────────────────────────
test('TC-032 | Clicking nav tabs updates the page location', async ({ page }) => {
  await page.goto(`/part/${testPartId}/`);

  // Try clicking the Parameters tab link
  const parametersTab = page.locator(
    'a[href*="parameters"], a:has-text("Parameters"), [data-tab="parameters"]'
  ).first();

  if (await parametersTab.isVisible()) {
    await parametersTab.click();
    await page.waitForTimeout(500);

    const loc = await PageLocation.detect(page);
    expect(loc.type).toBe('part-detail');
    // Tab should be reflected in URL or DOM
    const isParametersTab = loc.tab === 'parameters' ||
      page.url().includes('parameters');
    expect(isParametersTab, 'Parameters tab should be active').toBe(true);
  }
});

// ── TC-033: Edit part attributes ──────────────────────────────────────────
test('TC-033 | Part edit button is accessible from detail view', async ({ page }) => {
  await page.goto(`/part/${testPartId}/`);

  const editBtn = page.locator(
    'a[href*="edit"], button:has-text("Edit"), .fa-edit'
  ).first();

  await expect(editBtn).toBeVisible({ timeout: 5_000 });
});

// ── TC-034: Inactive part displays visual indicator ───────────────────────
test('TC-034 | Inactive part shows inactive badge/label', async ({ page }) => {
  // Create an inactive part
  const inactivePart = await api.createPart({
    name: `Inactive_${Date.now()}`,
    active: false,
  });

  await page.goto(`/part/${inactivePart.pk}/`);

  // Look for "Inactive" badge or label
  const inactiveBadge = page.locator(
    '.label-danger:has-text("Inactive"), .badge:has-text("Inactive"), ' +
    '[class*="inactive"], .text-danger:has-text("Inactive")'
  );

  await expect(inactiveBadge.first()).toBeVisible({ timeout: 5_000 });
  await api.deletePart(inactivePart.pk as number);
});
