import { test, expect } from '@playwright/test';

test('test', async ({ page }) => {
  await page.goto('https://stake.bet/');
  await page.getByTestId('header-casino-link').click();
  await page.getByRole('link', { name: 'mines mines Stake Originals' }).click();
  await page.getByTestId('cashout-button').click();
  await page.getByTestId('input-game-amount').click();
  await page.getByTestId('input-game-amount').fill('0');
  await page.getByTestId('input-game-amount').press('Enter');
 
  await page.getByTestId('mines-count').selectOption('3');

  await page.getByTestId('mines-count').click();
  await page.getByTestId('bet-button').click();

   page.locator(".wrap > button:nth-child(2)").click()
    page.locator(".wrap > button:nth-child(3)").click()
    page.get_by_test_id("bet-button").click()
    page.locator("button:nth-child(11)").click()
    page.locator("button:nth-child(19)").click()
    page.locator("button:nth-child(20)").click()
    page.locator("button:nth-child(8)").click()
    page.locator(".wrap > button:nth-child(2)").click()
    page.locator(".tile").first.click()
    page.get_by_test_id("cashout-button").click()
    page.get_by_test_id("bet-button").click()
    page.locator("button:nth-child(25)").click()
    page.locator("button:nth-child(12)").click()
    page.locator("button:nth-child(11)").click()
    page.get_by_test_id("cashout-button").click()
});