import pytest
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


@pytest.mark.parametrize(
    ("username", "password", "error_message"),
    [
        ("invalid_student", "Password123", "Your username is invalid!"),
        ("student", "invalid_password", "Your password is invalid!"),
    ],
)
def test_login_rejects_invalid_credentials(
    page: Page, username: str, password: str, error_message: str
):
    page.goto("https://practicetestautomation.com/practice-test-login/")

    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url(
        "https://practicetestautomation.com/practice-test-login/"
    )
    expect(page.get_by_text(error_message)).to_be_visible()
