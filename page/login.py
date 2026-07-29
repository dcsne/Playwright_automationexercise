from helper import assert_expected_page
from playwright.sync_api import Page
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from page.signup import SignupPage

LOGIN_PAGE = 'https://automationexercise.com/login'
LOGIN_PAGE_TITLE = 'Automation Exercise - Signup / Login'

class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.signup_name = page.locator('[data-qa="signup-name"]')
        self.signup_email = page.locator('[data-qa="signup-email"]')
        self.button_signup = page.locator('[data-qa="signup-button"]')

    def fill_signup(self, name: str, email: str) -> None:
        self.signup_name.fill(name)
        self.signup_email.fill(email)
        
    def continue_signup(self) -> 'SignupPage':
        from page.signup import SignupPage
        self.button_signup.click()
        return SignupPage(self.page)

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