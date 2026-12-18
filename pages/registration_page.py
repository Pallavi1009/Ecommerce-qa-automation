
class RegistrationPage:

    def __init__(self, page):
        self.page = page

    # Signup section
    def enter_name(self, name):
        self.page.locator("[data-qa='signup-name']").fill(name)

    def enter_email(self, email):
        self.page.locator("[data-qa='signup-email']").fill(email)

    def click_signup(self):
        self.page.locator("[data-qa='signup-button']").click()

    # Account information
    def enter_password(self, password):
        self.page.locator("[data-qa='password']").fill(password)

    def select_gender(self, gender):
        self.page.locator(f"#id_gender{gender}").check()

    def select_day(self, day):
        self.page.locator("[data-qa='days']").select_option(label=day)

    def select_month(self, month):
        self.page.locator("[data-qa='months']").select_option(label=month)

    def select_year(self, year):
        self.page.locator("[data-qa='years']").select_option(label=year)

    # Personal information
    def enter_first_name(self, first_name):
        self.page.locator("[data-qa='first_name']").fill(first_name)

    def enter_last_name(self, last_name):
        self.page.locator("[data-qa='last_name']").fill(last_name)

    def enter_company(self, company):
        self.page.locator("[data-qa='company']").fill(company)

    # Address information
    def enter_address(self, address):
        self.page.locator("[data-qa='address']").fill(address)

    def enter_address2(self, address2):
        self.page.locator("[data-qa='address2']").fill(address2)

    def select_country(self, country):
        self.page.locator("[data-qa='country']").select_option(label=country)

    def enter_state(self, state):
        self.page.locator("[data-qa='state']").fill(state)

    def enter_city(self, city):
        self.page.locator("[data-qa='city']").fill(city)

    def enter_zipcode(self, zipcode):
        self.page.locator("[data-qa='zipcode']").fill(zipcode)

    # Contact information
    def enter_mobile_number(self, mobile_number):
        self.page.locator("[data-qa='mobile_number']").fill(mobile_number)

    # Account completion
    def click_create_account(self):
        self.page.locator("[data-qa='create-account']").click()

    def click_continue(self):
        self.page.locator("[data-qa='continue-button']").click()
