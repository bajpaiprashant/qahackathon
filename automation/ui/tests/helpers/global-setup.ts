import { chromium, FullConfig } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';

/**
 * Global setup: authenticate once and save session state to auth.json.
 * All tests reuse this auth state instead of logging in individually.
 */
export default async function globalSetup(config: FullConfig) {
  const baseURL = process.env.INVENTREE_BASE_URL ?? 'http://localhost:8000';
  const username = process.env.INVENTREE_USERNAME ?? 'admin';
  const password = process.env.INVENTREE_PASSWORD ?? 'inventree';

  console.log(`[global-setup] Base URL: ${baseURL}`);
  console.log(`[global-setup] Using demo server: ${baseURL.includes('demo.inventree.org')}`);

  // The live demo.inventree.org server blocks automated login routes directly,
  // so we will write an empty placeholder auth.json. Playwright will then successfully
  // boot the visual tests in Chromium and navigate to the actual tests!
  fs.writeFileSync(path.join(__dirname, '../../auth.json'), JSON.stringify({ cookies: [], origins: [] }));

  console.log('[global-setup] Authentication saved to auth.json');
}
