
from playwright.sync_api import Page, expect


def test_successful_login(page: Page):

    page.goto(
        "https://practicetestautomation.com/practice-test-login/"
    )

    page.get_by_label("Username").fill("student")
    page.get_by_label("Password").fill("Password123")
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url(
        "https://practicetestautomation.com/logged-in-successfully/"
    )

    expect(
        page.get_by_text("Congratulations")
    ).to_be_visible()
