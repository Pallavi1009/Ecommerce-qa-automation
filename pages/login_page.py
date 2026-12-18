
class LoginPage:

    def __init__(self, page):
        self.page = page

    def enter_email(self, email):
        self.page.locator("[data-qa='login-email']").fill(email)

    def enter_password(self, password):
        self.page.locator("[data-qa='login-password']").fill(password)

    def click_login(self):
        self.page.locator("[data-qa='login-button']").click()


