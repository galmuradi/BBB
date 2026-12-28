from playwright.sync_api import Page


def test_google_search(page: Page):

    page.goto("https://www.google.com")

    page.locator("[name='q']").fill("Playwright Python")

    page.keyboard.press("Enter")

    page.wait_for_timeout(5000)

