from playwright.sync_api import expect


def test_google_search(page):

    # Step 1: Open Google
    page.goto("https://www.google.com")

    # Step 2: Verify the page title
    expect(page).to_have_title("Google")

    # Step 3: Print success message
    print("Google test passed successfully!")
    Print("test change")
