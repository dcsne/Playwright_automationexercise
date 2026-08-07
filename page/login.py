from helper import assert_expected_page
from playwright.sync_api import Page
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from page.signup import SignupPage
    from page.home import Homepage

LOGIN_PAGE = 'https://automationexercise.com/login'
LOGIN_PAGE_TITLE = 'Automation Exercise - Signup / Login'

class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.signup_name = page.locator('[data-qa="signup-name"]')
        self.signup_email = page.locator('[data-qa="signup-email"]')
        self.signup_button = page.locator('[data-qa="signup-button"]')
        self.login_email = page.locator('[data-qa="login-email"]')
        self.login_password = page.locator('[data-qa="login-password"]')
        self.login_button = page.locator('[data-qa="login-button"]')
        self.incorrect_password_msg = page.get_by_text('Your email or password is incorrect!')
        self.email_exist_msg = page.get_by_text('Email Address already exist!')

    


    def fill_signup(self, name: str, email: str) -> None:
        self.signup_name.fill(name)
        self.signup_email.fill(email)

    def fill_login(self, email: str, password: str) -> None:
        self.login_email.fill(email)
        self.login_password.fill(password)
        
    def continue_signup(self) -> 'SignupPage':
        from page.signup import SignupPage
        self.signup_button.click()
        return SignupPage(self.page)
    
    def confirm_login(self) -> 'Homepage':
        from page.home import Homepage
        self.login_button.click()
        return Homepage(self.page)

    def assert_incorrect_password_msg(self) -> None:
        self.incorrect_password_msg.wait_for(state='visible')
        assert self.incorrect_password_msg.is_visible()

    def assert_email_exist_msg(self) -> None:
            self.email_exist_msg.wait_for(state='visible')
            assert self.email_exist_msg.is_visible()

    


    def assert_page(self) -> None:
        assert_expected_page(self.page, LOGIN_PAGE, LOGIN_PAGE_TITLE)
        
       

    
def main():
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        
        page = browser.new_page()
        page.goto(LOGIN_PAGE)
        
        obj = LoginPage(page)
        obj.assert_page()
        obj.fill('Dennis', 'test@email.com')
        page.pause()
        
        obj.confirm()


if __name__ == "__main__":
    main()