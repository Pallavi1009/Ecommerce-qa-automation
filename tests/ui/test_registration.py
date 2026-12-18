from uuid import uuid4
from playwright.sync_api import expect
from utilities.test_data import generate_unique_email, generate_unique_name
from pages.registration_page import RegistrationPage
from utilities.logger import get_logger

logger = get_logger("Registration")

def test_registration_form_elements_visible(page, base_url):
    page.goto(f"{base_url}/signup", wait_until="commit")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")
    signup_button = page.locator("[data-qa='signup-button']")

    expect(name).to_be_visible()
    expect(email).to_be_visible()
    expect(signup_button).to_be_visible()

#Test Data Generation Functions
def test_registration_form_accepts_input(page, base_url):
    page.goto(
        f"{base_url}/login", wait_until="domcontentloaded", timeout=60000
    )

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")

    unique_email = generate_unique_email()
    unique_name = generate_unique_name()

    name.fill(unique_name)
    email.fill(unique_email)

    expect(name).to_have_value(unique_name)
    expect(email).to_have_value(unique_email)


def test_account_information_elements_visible(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit",timeout=60000)

    # Enter signup details
    page.locator("[data-qa='signup-name']").fill("Test User")
    page.locator("[data-qa='signup-email']").fill(
        "testuser202612@example.com"
    )

    # Click Signup
    page.locator("[data-qa='signup-button']").click()

    # Verify account information page
    expect(
        page.get_by_text("Enter Account Information")
    ).to_be_visible()

    # Verify account information fields
    expect(page.locator("#id_gender1")).to_be_visible()
    expect(page.locator("[data-qa='password']")).to_be_visible()
    expect(page.locator("[data-qa='days']")).to_be_visible()
    expect(page.locator("[data-qa='months']")).to_be_visible()
    expect(page.locator("[data-qa='years']")).to_be_visible()


def test_address_information_form_accepts_input(page, base_url):
    page.goto(f"{base_url}/login", wait_until="domcontentloaded", timeout=60000)

    # Generate a unique email
    unique_email = f"testuser_{uuid4().hex[:8]}@example.com"

    # Enter initial signup details
    page.locator("[data-qa='signup-name']").fill("Test User")
    page.locator("[data-qa='signup-email']").fill(unique_email)

    # Locate Signup button
    signup_button = page.locator("[data-qa='signup-button']")

    # Debugging information
    print("Page title:", page.title())
    print("Page URL:", page.url)
    print("Button visible:", signup_button.is_visible())
    print("Button enabled:", signup_button.is_enabled())
    print("Button position:", signup_button.bounding_box())
    print("Page content:")
    print(page.locator("body").inner_text()[:2000])

    # Save screenshot for investigation
    page.screenshot(
        path="screenshots/signup_debug.png",
        full_page=True
    )

    # Click Signup
    signup_button.click(timeout=60000)

    # Verify account information page
    expect(page.locator("[data-qa='password']")).to_be_visible(
        timeout=15000
    )

    # Fill account information
    page.locator("[data-qa='password']").fill("Test@12345")
    page.locator("#id_gender1").check()
    page.locator("[data-qa='days']").select_option(label="10")
    page.locator("[data-qa='months']").select_option(label="January")
    page.locator("[data-qa='years']").select_option(label="2000")

    # Fill address information
    page.locator("[data-qa='first_name']").fill("Test")
    page.locator("[data-qa='last_name']").fill("User")
    page.locator("[data-qa='company']").fill("Test Company")
    page.locator("[data-qa='address']").fill("123 Test Street")
    page.locator("[data-qa='address2']").fill("Apartment 2")
    page.locator("[data-qa='country']").select_option(label="India")
    page.locator("[data-qa='state']").fill("Maharashtra")
    page.locator("[data-qa='city']").fill("Nagpur")
    page.locator("[data-qa='zipcode']").fill("440001")
    page.locator("[data-qa='mobile_number']").fill("9876543210")

    # Verify entered address information
    expect(page.locator("[data-qa='first_name']")).to_have_value("Test")
    expect(page.locator("[data-qa='last_name']")).to_have_value("User")
    expect(page.locator("[data-qa='company']")).to_have_value("Test Company")
    expect(page.locator("[data-qa='address']")).to_have_value("123 Test Street")
    expect(page.locator("[data-qa='address2']")).to_have_value("Apartment 2")
    expect(page.locator("[data-qa='country']")).to_have_value("India")
    expect(page.locator("[data-qa='state']")).to_have_value("Maharashtra")
    expect(page.locator("[data-qa='city']")).to_have_value("Nagpur")
    expect(page.locator("[data-qa='zipcode']")).to_have_value("440001")
    expect(page.locator("[data-qa='mobile_number']")).to_have_value("9876543210")

    # Verify Create Account button
    expect(page.locator("[data-qa='create-account']")).to_be_visible()


def test_user_can_create_account(page, base_url):
    # Open signup page
    page.goto(f"{base_url}/login", wait_until="commit")

    # Generate unique email
    unique_email = f"testuser_{uuid4().hex[:8]}@example.com"

    # Complete initial signup form
    page.locator("[data-qa='signup-name']").fill("Test User")
    page.locator("[data-qa='signup-email']").fill(unique_email)

    # Click Signup
    page.locator("[data-qa='signup-button']").click(no_wait_after=True)

    # Verify account information page
    expect(page.locator("[data-qa='password']")).to_be_visible(
        timeout=15000
    )

    # Account information
    page.locator("[data-qa='password']").fill("Test@12345")
    page.locator("#id_gender1").check()

    page.locator("[data-qa='days']").select_option(label="10")
    page.locator("[data-qa='months']").select_option(label="January")
    page.locator("[data-qa='years']").select_option(label="2000")

    # Address information
    page.locator("[data-qa='first_name']").fill("Test")
    page.locator("[data-qa='last_name']").fill("User")
    page.locator("[data-qa='company']").fill("Test Company")
    page.locator("[data-qa='address']").fill("123 Test Street")
    page.locator("[data-qa='address2']").fill("Apartment 2")
    page.locator("[data-qa='country']").select_option(label="India")
    page.locator("[data-qa='state']").fill("Maharashtra")
    page.locator("[data-qa='city']").fill("Nagpur")
    page.locator("[data-qa='zipcode']").fill("440001")
    page.locator("[data-qa='mobile_number']").fill("9876543210")

    # Click Create Account
    page.locator("[data-qa='create-account']").click(no_wait_after=True)

    # Verify account creation confirmation
    expect(page.get_by_text("ACCOUNT CREATED!")).to_be_visible(
        timeout=15000
    )

    # Verify Continue button
    expect(page.locator("[data-qa='continue-button']")).to_be_visible()


def test_registration_with_invalid_email(page, base_url):
    # Open signup page
    page.goto(f"{base_url}/login", wait_until="commit")

    # Locate signup fields
    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")
    signup_button = page.locator("[data-qa='signup-button']")

    # Enter registration details
    name.fill("Test User")
    email.fill("invalid-email")

    # Verify email field uses HTML email validation
    expect(email).to_have_attribute("type", "email")

    # Check browser's built-in email validation
    is_valid = email.evaluate("(element) => element.checkValidity()")

    assert is_valid is False, "Invalid email was accepted by browser validation"

    # Attempt to submit the form
    signup_button.click()

    # Verify submission was prevented
    expect(page).to_have_url(f"{base_url}/login")
    expect(email).to_have_value("invalid-email")


def test_registration_with_empty_fields(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")
    signup_button = page.locator("[data-qa='signup-button']")

    expect(name).to_have_attribute("required", "")
    expect(email).to_have_attribute("required", "")

    signup_button.click()

    expect(page).to_have_url(f"{base_url}/login")

    expect(name).to_have_value("")
    expect(email).to_have_value("")


def test_registration_with_missing_name(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")
    signup_button = page.locator("[data-qa='signup-button']")

    email.fill("testuser@example.com")

    expect(name).to_have_attribute("required", "")

    is_valid = name.evaluate("(element) => element.checkValidity()")

    assert is_valid is False, "Registration accepted without a name"

    signup_button.click()

    expect(page).to_have_url(f"{base_url}/login")
    expect(name).to_have_value("")
    expect(email).to_have_value("testuser@example.com")


def test_registration_with_missing_email(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")
    signup_button = page.locator("[data-qa='signup-button']")

    name.fill("Test User")

    expect(email).to_have_attribute("required", "")

    is_valid = email.evaluate("(element) => element.checkValidity()")

    assert is_valid is False, "Registration accepted without an email"

    signup_button.click()

    expect(page).to_have_url(f"{base_url}/login")
    expect(name).to_have_value("Test User")
    expect(email).to_have_value("")


def test_registration_field_types(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")

    expect(name).to_have_attribute("type", "text")
    expect(email).to_have_attribute("type", "email")


def test_registration_form_accepts_valid_input(page, base_url):
    page.goto(f"{base_url}/login", wait_until="domcontentloaded")

    name = page.locator("[data-qa='signup-name']")
    email = page.locator("[data-qa='signup-email']")

    unique_email = f"testuser_{uuid4().hex[:8]}@example.com"

    name.fill("Test User")
    email.fill(unique_email)

    expect(name).to_have_value("Test User")
    expect(email).to_have_value(unique_email)


def test_open_account_information_page(page, base_url):
    page.goto(f"{base_url}/login", wait_until="commit")

    unique_email = f"testuser_{uuid4().hex[:8]}@example.com"

    page.locator("[data-qa='signup-name']").fill("Test User")
    page.locator("[data-qa='signup-email']").fill(unique_email)

    page.locator("[data-qa='signup-button']").click()

    expect(page.locator("[data-qa='password']")).to_be_visible(timeout=15000)
    logger.info("Account Information page opened successfully.")


def test_account_information_form_elements_visible(page, base_url):
    test_open_account_information_page(page, base_url)

    expect(page.get_by_text("Enter Account Information")).to_be_visible()
    expect(page.locator("#id_gender1")).to_be_visible()
    expect(page.locator("#id_gender2")).to_be_visible()
    expect(page.locator("[data-qa='password']")).to_be_visible()
    expect(page.locator("[data-qa='days']")).to_be_visible()
    expect(page.locator("[data-qa='months']")).to_be_visible()
    expect(page.locator("[data-qa='years']")).to_be_visible()


def test_password_field_accepts_input(page, base_url):
    test_open_account_information_page(page, base_url)

    password = page.locator("[data-qa='password']")

    password.fill("Test@12345")

    expect(password).to_have_value("Test@12345")
    expect(password).to_have_attribute("type", "password")


def test_gender_selection(page, base_url):
    test_open_account_information_page(page, base_url)

    male = page.locator("#id_gender1")
    female = page.locator("#id_gender2")

    male.check()

    expect(male).to_be_checked()
    expect(female).not_to_be_checked()

    female.check()

    expect(female).to_be_checked()
    expect(male).not_to_be_checked()


def test_date_of_birth_selection(page, base_url):
    test_open_account_information_page(page, base_url)

    day = page.locator("[data-qa='days']")
    month = page.locator("[data-qa='months']")
    year = page.locator("[data-qa='years']")

    day.select_option(label="10")
    month.select_option(label="January")
    year.select_option(label="2000")

    expect(day).to_have_value("10")
    expect(month).to_have_value("1")
    expect(year).to_have_value("2000")


def test_newsletter_and_offers_checkboxes(page, base_url):
    test_open_account_information_page(page, base_url)

    newsletter = page.locator("#newsletter")
    offers = page.locator("#optin")

    newsletter.check()
    offers.check()

    expect(newsletter).to_be_checked()
    expect(offers).to_be_checked()

    newsletter.uncheck()
    offers.uncheck()

    expect(newsletter).not_to_be_checked()
    expect(offers).not_to_be_checked()


def test_address_information_fields_accept_input(page, base_url):
    test_open_account_information_page(page, base_url)

    page.locator("[data-qa='first_name']").fill("Test")
    page.locator("[data-qa='last_name']").fill("User")
    page.locator("[data-qa='company']").fill("Test Company")
    page.locator("[data-qa='address']").fill("123 Test Street")
    page.locator("[data-qa='address2']").fill("Apartment 2")
    page.locator("[data-qa='country']").select_option(label="India")
    page.locator("[data-qa='state']").fill("Maharashtra")
    page.locator("[data-qa='city']").fill("Nagpur")
    page.locator("[data-qa='zipcode']").fill("440001")
    page.locator("[data-qa='mobile_number']").fill("9876543210")

    expect(page.locator("[data-qa='first_name']")).to_have_value("Test")
    expect(page.locator("[data-qa='last_name']")).to_have_value("User")
    expect(page.locator("[data-qa='company']")).to_have_value("Test Company")
    expect(page.locator("[data-qa='address']")).to_have_value("123 Test Street")
    expect(page.locator("[data-qa='address2']")).to_have_value("Apartment 2")
    expect(page.locator("[data-qa='country']")).to_have_value("India")
    expect(page.locator("[data-qa='state']")).to_have_value("Maharashtra")
    expect(page.locator("[data-qa='city']")).to_have_value("Nagpur")
    expect(page.locator("[data-qa='zipcode']")).to_have_value("440001")
    expect(page.locator("[data-qa='mobile_number']")).to_have_value("9876543210")


def test_create_account_button_visible(page, base_url):
    test_open_account_information_page(page, base_url)

    create_account = page.locator("[data-qa='create-account']")

    expect(create_account).to_be_visible()
    expect(create_account).to_be_enabled()


def test_user_can_register_successfully(page, base_url):
    test_open_account_information_page(page, base_url)

    page.locator("[data-qa='password']").fill("Test@12345")

    page.locator("#id_gender1").check()

    page.locator("[data-qa='days']").select_option(label="10")
    page.locator("[data-qa='months']").select_option(label="January")
    page.locator("[data-qa='years']").select_option(label="2000")

    page.locator("[data-qa='first_name']").fill("Test")
    page.locator("[data-qa='last_name']").fill("User")
    page.locator("[data-qa='company']").fill("Test Company")
    page.locator("[data-qa='address']").fill("123 Test Street")
    page.locator("[data-qa='address2']").fill("Apartment 2")
    page.locator("[data-qa='country']").select_option(label="India")
    page.locator("[data-qa='state']").fill("Maharashtra")
    page.locator("[data-qa='city']").fill("Nagpur")
    page.locator("[data-qa='zipcode']").fill("440001")
    page.locator("[data-qa='mobile_number']").fill("9876543210")

    page.locator("[data-qa='create-account']").click()

    expect(page.get_by_text("ACCOUNT CREATED!")).to_be_visible(timeout=15000)
    expect(page.locator("[data-qa='continue-button']")).to_be_visible()


def test_user_can_register_successfully(page, base_url):

    logger.info("Starting user registration test")

    # Open the account information page
    test_open_account_information_page(page, base_url)

    # Create RegistrationPage object
    registration = RegistrationPage(page)

    logger.info("Entering account information")

    # Enter account information
    registration.enter_password("Test@12345")
    registration.select_gender("1")

    # Select date of birth
    registration.select_day("10")
    registration.select_month("January")
    registration.select_year("2000")

    # Enter personal information
    registration.enter_first_name("Test")
    registration.enter_last_name("User")
    registration.enter_company("Test Company")

    # Enter address information
    registration.enter_address("123 Test Street")
    registration.enter_address2("Apartment 2")
    registration.select_country("India")
    registration.enter_state("Maharashtra")
    registration.enter_city("Nagpur")
    registration.enter_zipcode("440001")

    # Enter contact information
    registration.enter_mobile_number("9876543210")

    logger.info("All registration details entered")

    # Create account
    logger.info("Clicking create account button")
    registration.click_create_account()

    # Verify successful registration
    expect(page.get_by_text("ACCOUNT CREATED!")).to_be_visible(timeout=15000)
    expect(page.locator("[data-qa='continue-button']")).to_be_visible()

    logger.info("User registration completed successfully")