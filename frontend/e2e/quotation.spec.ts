import {
  test,
  expect,
} from '@playwright/test'

test('designer can configure and price a sample book',
  async ({ page }) => {

    await page.goto('/')

    await page.getByLabel('Customer name')
      .fill('Example Interiors')

    await page.getByLabel('Cotton', {
      exact: true
    }).check()

    await page.getByLabel('White', {
      exact: true
    }).check()

    await page.getByLabel('Number of sample books')
      .fill('100')

    const futureDate = new Date()

    futureDate.setDate(
      futureDate.getDate() + 30
    )

    await page.getByLabel('Required delivery date')
      .fill(
        futureDate.toISOString().slice(0, 10)
      )

    await page.getByRole('button', {
      name: 'Calculate quotation'
    }).click()

    await expect(
      page.getByTestId('quote-total')
    ).toBeVisible()

    await expect(
      page.getByText('100 total swatches')
    ).toBeVisible()

    await page.getByRole('button', {
      name: 'Save quotation'
    }).click()

    await expect(
      page.getByRole('status')
    ).toContainText('Saved quotation:')

  }
)