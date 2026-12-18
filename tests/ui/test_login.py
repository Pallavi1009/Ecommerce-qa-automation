from playwright.sync_api import expect
from pages.login_page import LoginPage
from utilities.logger import get_logger

logger = get_logger("Login")

def test_login_form_elements_visible(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    email = page.locator("[data-qa='login-email']")
    password = page.locator("[data-qa='login-password']")
    login_button = page.locator("[data-qa='login-button']")

    expect(email).to_be_visible()
    expect(password).to_be_visible()
    expect(login_button).to_be_visible()

def test_login_form_accepts_input(page, base_url):
    page.goto(f"{base_url}/login", wait_until="domcontentloaded")

    email = page.locator("[data-qa='login-email']")
    password = page.locator("[data-qa='login-password']")

    email.fill("test@example.com")
    password.fill("TestPassword123")

    expect(email).to_have_value("test@example.com")
    expect(password).to_have_value("TestPassword123")

def test_login_with_invalid_credentials(page, base_url):
    page.goto(f"{base_url}/login", wait_until="domcontentloaded")

    email = page.locator("[data-qa='login-email']")
    password = page.locator("[data-qa='login-password']")
    login_button = page.locator("[data-qa='login-button']")

    email.fill("wronguser@example.com")
    password.fill("WrongPassword123")

    login_button.click()

    error_message = page.locator(
        "text=Your email or password is incorrect!"
    )
    expect(error_message).to_be_visible()

def test_login_with_empty_fields(page, base_url):
    page.goto(f"{base_url}/login", wait_until="domcontentloaded")

    login_button = page.locator("[data-qa='login-button']")

    login_button.click()

    expect(page).to_have_url(f"{base_url}/login")


def test_login_with_valid_credentials(page, base_url):

    logger.info("Starting valid login test")

    page.goto(f"{base_url}/login")

    # Create LoginPage object
    login = LoginPage(page)

    logger.info("Entering login credentials")

    # Perform login actions
    login.enter_email("pallavimutkule99@gmail.com")
    login.enter_password("Pranali2#")

    logger.info("Clicking login button")

    login.click_login()

    # Verify successful login
    expect(page.get_by_text("Logged in as")).to_be_visible()

    logger.info("Login successful")