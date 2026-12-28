import re
from playwright.sync_api import Page, expect


def test_playwright_homepage(page: Page):
    page.goto("https://playwright.dev/")
     Python_Playwright/tests/pytestdebug.log
?? Python_Playwright/tests/report.html
?? Python_Playwright/tests/screenshots/
?? Python_Playwright/tests/test_dashboard.py
?? Python_Playwright/tests/test_google.py
?? Python_Playwright/tests/test_playwright_homepage.py
?? assets/
?? report.html(page).to_have_title(re.compile("Playwright"))


def test_get_started(page: Page):
    page.goto("https://playwright.dev/")
    page.get_by_role("link", name="Get started").click()
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()