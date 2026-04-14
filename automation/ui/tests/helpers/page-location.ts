/**
 * PageLocationDetector — identifies WHERE in the InvenTree app the test currently is.
 *
 * Usage in tests:
 *   const loc = await PageLocation.detect(page);
 *   console.log(loc.toString());  // e.g. "Part Detail › Parameters tab (id=42)"
 *   expect(loc.type).toBe('part-detail');
 *   expect(loc.tab).toBe('parameters');
 */

import { Page } from '@playwright/test';

// ─────────────────────────── Types ───────────────────────────────────────────

export type PageType =
  | 'login'
  | 'dashboard'
  | 'parts-list'
  | 'part-detail'
  | 'part-create'
  | 'part-import'
  | 'part-category'
  | 'part-category-list'
  | 'stock-list'
  | 'stock-detail'
  | 'build-list'
  | 'build-detail'
  | 'settings'
  | 'admin'
  | 'unknown';

export type PartDetailTab =
  | 'overview'
  | 'stock'
  | 'bom'
  | 'allocated'
  | 'builds'
  | 'parameters'
  | 'variants'
  | 'revisions'
  | 'attachments'
  | 'related'
  | 'tests'
  | 'suppliers'
  | 'manufacturer-parts'
  | 'unknown';

export interface PageLocation {
  /** Detected page type */
  type: PageType;
  /** Numeric ID extracted from URL (e.g. part id, category id) */
  id?: number;
  /** Active tab on detail pages */
  tab?: PartDetailTab;
  /** Full URL at time of detection */
  url: string;
  /** Human-readable breadcrumb */
  breadcrumb: string;
  /** Raw URL pathname */
  pathname: string;
  /** Raw query params */
  searchParams: URLSearchParams;
}

// ─────────────────────── URL pattern registry ────────────────────────────────

const URL_PATTERNS: Array<{
  pattern: RegExp;
  type: PageType;
  idGroup?: number;
}> = [
  { pattern: /^\/accounts\/login/, type: 'login' },
  { pattern: /^\/web\/$|^\/$/, type: 'dashboard' },
  { pattern: /^\/part\/(\d+)\/?/, type: 'part-detail', idGroup: 1 },
  { pattern: /^\/part\/create\/?/, type: 'part-create' },
  { pattern: /^\/part\/import\/?/, type: 'part-import' },
  { pattern: /^\/part\/category\/(\d+)\/?/, type: 'part-category', idGroup: 1 },
  { pattern: /^\/part\/category\/?$/, type: 'part-category-list' },
  { pattern: /^\/part\/?$/, type: 'parts-list' },
  { pattern: /^\/stock\/(\d+)\/?/, type: 'stock-detail', idGroup: 1 },
  { pattern: /^\/stock\/?$/, type: 'stock-list' },
  { pattern: /^\/build\/(\d+)\/?/, type: 'build-detail', idGroup: 1 },
  { pattern: /^\/build\/?$/, type: 'build-list' },
  { pattern: /^\/settings\//, type: 'settings' },
  { pattern: /^\/admin\//, type: 'admin' },
];

// Tab display-param values used by InvenTree
const TAB_PARAM_MAP: Record<string, PartDetailTab> = {
  stock:       'stock',
  bom:         'bom',
  allocated:   'allocated',
  build:       'builds',
  builds:      'builds',
  parameters:  'parameters',
  variants:    'variants',
  revisions:   'revisions',
  attachments: 'attachments',
  related:     'related',
  tests:       'tests',
  test:        'tests',
  suppliers:   'suppliers',
  manufacturer: 'manufacturer-parts',
};

// Fallback: detect active tab from DOM when no URL query param is present
async function detectTabFromDOM(page: Page): Promise<PartDetailTab> {
  try {
    // InvenTree uses Bootstrap tabs — active tab has "active" class
    const activeTabText = await page
      .locator('.nav-tabs .nav-link.active, .nav-pills .nav-link.active')
      .first()
      .textContent({ timeout: 2000 });

    if (!activeTabText) return 'overview';

    const normalized = activeTabText.trim().toLowerCase();
    for (const [key, tab] of Object.entries(TAB_PARAM_MAP)) {
      if (normalized.includes(key)) return tab;
    }
    return 'overview';
  } catch {
    return 'overview';
  }
}

// ─────────────────────────── Detector ────────────────────────────────────────

export class PageLocationDetector {
  /**
   * Detect current page location from the Playwright Page object.
   * Inspects URL + DOM to build a structured PageLocation.
   */
  static async detect(page: Page): Promise<PageLocation> {
    const url = page.url();
    let parsedUrl: URL;

    try {
      parsedUrl = new URL(url);
    } catch {
      return {
        type: 'unknown',
        url,
        breadcrumb: 'Unknown page',
        pathname: url,
        searchParams: new URLSearchParams(),
      };
    }

    const { pathname, searchParams } = parsedUrl;

    // Match against URL patterns
    let matchedType: PageType = 'unknown';
    let id: number | undefined;

    for (const entry of URL_PATTERNS) {
      const match = pathname.match(entry.pattern);
      if (match) {
        matchedType = entry.type;
        if (entry.idGroup !== undefined && match[entry.idGroup]) {
          id = parseInt(match[entry.idGroup], 10);
        }
        break;
      }
    }

    // Determine active tab for detail pages
    let tab: PartDetailTab | undefined;
    if (matchedType === 'part-detail' || matchedType === 'part-category') {
      const displayParam = searchParams.get('display') ?? searchParams.get('tab') ?? '';
      tab = TAB_PARAM_MAP[displayParam.toLowerCase()] ?? await detectTabFromDOM(page);
    }

    const breadcrumb = buildBreadcrumb(matchedType, id, tab);

    return { type: matchedType, id, tab, url, breadcrumb, pathname, searchParams };
  }

  /**
   * Assert that the page is at the expected location.
   * Throws a descriptive error if the assertion fails.
   */
  static async assertAt(
    page: Page,
    expected: Partial<Pick<PageLocation, 'type' | 'id' | 'tab'>>,
    message?: string,
  ): Promise<PageLocation> {
    const loc = await this.detect(page);
    const errors: string[] = [];

    if (expected.type !== undefined && loc.type !== expected.type) {
      errors.push(`  type: expected "${expected.type}", got "${loc.type}"`);
    }
    if (expected.id !== undefined && loc.id !== expected.id) {
      errors.push(`  id: expected ${expected.id}, got ${loc.id}`);
    }
    if (expected.tab !== undefined && loc.tab !== expected.tab) {
      errors.push(`  tab: expected "${expected.tab}", got "${loc.tab}"`);
    }

    if (errors.length > 0) {
      const prefix = message ? `${message}\n` : '';
      throw new Error(
        `${prefix}Page location mismatch at ${loc.url}:\n${errors.join('\n')}\n` +
        `  Current location: ${loc.breadcrumb}`,
      );
    }

    return loc;
  }

  /**
   * Wait until the page navigates to an expected location.
   */
  static async waitForLocation(
    page: Page,
    expected: Partial<Pick<PageLocation, 'type' | 'id' | 'tab'>>,
    timeout = 10_000,
  ): Promise<PageLocation> {
    const deadline = Date.now() + timeout;

    while (Date.now() < deadline) {
      try {
        return await this.assertAt(page, expected);
      } catch {
        await page.waitForTimeout(300);
      }
    }

    const loc = await this.detect(page);
    throw new Error(
      `Timed out waiting for location ${JSON.stringify(expected)}.\n` +
      `  Current location: ${loc.breadcrumb} (${loc.url})`,
    );
  }
}

// ──────────────────────── Breadcrumb builder ─────────────────────────────────

function buildBreadcrumb(type: PageType, id?: number, tab?: PartDetailTab): string {
  const idSuffix = id !== undefined ? ` (id=${id})` : '';
  const tabSuffix = tab && tab !== 'overview' ? ` › ${capitalize(tab)} tab` : '';

  switch (type) {
    case 'login':              return 'Login page';
    case 'dashboard':          return 'Dashboard';
    case 'parts-list':         return 'Parts › List';
    case 'part-create':        return 'Parts › Create new part';
    case 'part-import':        return 'Parts › Import';
    case 'part-detail':        return `Part Detail${idSuffix}${tabSuffix}`;
    case 'part-category':      return `Part Category${idSuffix}`;
    case 'part-category-list': return 'Parts › Category List';
    case 'stock-list':         return 'Stock › List';
    case 'stock-detail':       return `Stock Detail${idSuffix}`;
    case 'build-list':         return 'Build Orders › List';
    case 'build-detail':       return `Build Order${idSuffix}`;
    case 'settings':           return 'Settings';
    case 'admin':              return 'Admin panel';
    default:                   return 'Unknown page';
  }
}

function capitalize(s: string): string {
  return s.charAt(0).toUpperCase() + s.slice(1);
}

// ───────────────────── Convenience re-export ─────────────────────────────────

/** Shorthand: PageLocation.detect(page) */
export const PageLocation = PageLocationDetector;
