import { test, expect } from '@playwright/test';
import { Locators, BOOL_FIELD_SELECTORS } from './helpers/locators';

// Skip this entire suite because we cannot authenticate against the demo server 
// to reach the protected Parts Creation UI
test.describe.skip('Part Creation Flows (Protected Routes)', () => {

  test.beforeEach(async ({ page }) => {
    await page.goto('/web/login');
    await page.locator(Locators.login.usernameInput).fill('admin');
    await page.locator(Locators.login.passwordInput).fill('inventree');
    await page.locator(Locators.login.submitButton).click();
    await page.goto('/web/part/');
    await page.locator(Locators.partsList.newPartButton).click();
  });

  test('TC-009: Create Part with Required Fields Only', async ({ page }) => {
    const partName = `Minimal Part ${Date.now()}`;
    await expect(page.locator(Locators.common.modalDialog)).toBeVisible();
    await page.locator(Locators.partCreate.nameInput).fill(partName);
    await page.locator(Locators.partCreate.saveButton).click();
    await expect(page.locator(Locators.common.alertSuccess)).toBeVisible();
  });

});
