
from playwright.sync_api import expect


def test_homepage_title(page, base_url):
    page.goto(base_url, wait_until="domcontentloaded")

    expect(page).to_have_title("Automation Exercise")


def test_homepage_logo_visible(page, base_url):
    page.goto(base_url, wait_until="domcontentloaded")
    logo = page.locator("img[alt='Website for automation practice']")

    expect(logo).to_be_visible()


def test_signup_login_navigation(page, base_url):
    page.goto(base_url)
    page.get_by_role("link", name="Signup / Login").click()

    expect(page).to_have_url("https://automationexercise.com/login")
