from playwright.sync_api import expect
from fixture_login import logged_in_page


def test_dashboard(logged_in_page):

    # Receive the logged-in page from the fixture
    page = logged_in_page

    print("Login completed successfully!")

    # Verify login
    expect(page.get_by_text("Logged In Successfully")).to_be_visible()

    print("Dashboard loaded!")

    # Click Logout
    page.get_by_role("link", name="Log out").click()

    print("Logout completed!")

    # Pause to inspect the browser
    page.pause()
Print("test change")
