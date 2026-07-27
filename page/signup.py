from helper import assert_expected_page
from playwright.sync_api import Page
from datetime import datetime

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from page.account_created import AccountCreated

SIGNUP_PAGE = 'https://automationexercise.com/signup'
SIGNUP_PAGE_TITLE = 'Automation Exercise - Signup'

class SignupPage:
    def __init__(self, page: Page):
        self.page = page
        #id="id_gender1"
        self.title_mr = page.locator('#id_gender1')
        self.title_mrs = page.locator('#id_gender2')
        self.newsletter = page.locator('#newsletter')
        self.optin = page.locator('#optin')
        self.dob_day = page.locator('#days')
        self.dob_month = page.locator('#months')
        self.dob_year = page.locator('#years')

        self.header_account = page.get_by_role('heading', name='Enter Account Information')
        self.password = page.locator('[data-qa="password"]') 
        self.first_name = page.locator('[data-qa="first_name"]')  
        self.last_name = page.locator('[data-qa="last_name"]')  
        self.address = page.locator('[data-qa="address"]')  
        self.country = page.locator('[data-qa="country"]')  
        self.state = page.locator('[data-qa="state"]')  
        self.city = page.locator('[data-qa="city"]')  
        self.zipcode = page.locator('[data-qa="zipcode"]')  
        self.mobile = page.locator('[data-qa="mobile_number"]')
        self.confirm_button = page.locator('[data-qa="create-account"]')  


    def fill(self, customer: dict) -> None:
        if not isinstance(customer, dict):
            raise TypeError
        
        gender = customer.get('gender')
        if gender == 'm':
            self.title_mr.check()
        elif gender == 'f':
            self.title_mrs.check()

        self.password.fill(customer.get('password'))
        year, month, day = self.convert_datetime(customer.get('date_of_birth'))
        self.dob_day.select_option(day)
        self.dob_month.select_option(month)
        self.dob_year.select_option(year)
        self.newsletter.check()
        self.optin.check()
        self.first_name.fill(customer.get('first_name'))
        self.last_name.fill(customer.get('last_name'))  
        self.address.fill(customer.get('address')) 
        self.country.select_option(value=customer.get('country'))  
        self.state.fill(customer.get('state'))  
        self.city.fill(customer.get('city'))
        self.zipcode.fill(customer.get('zipcode'))
        self.mobile.fill(customer.get('mobile'))

    def confirm(self) -> 'AccountCreated':
        from page.account_created import AccountCreated
        self.confirm_button.click()
        return AccountCreated(self.page)

    def assert_page(self) -> None:
        assert_expected_page(self.page, SIGNUP_PAGE, SIGNUP_PAGE_TITLE)
        assert self.header_account.is_visible()

    def convert_datetime(self, yyymmdd: str) -> tuple[str, str, str]:
        """Convert a date so the selector can select the correct value"""
        date = datetime.strptime(yyymmdd, '%Y%m%d')
        year, month, day = date.strftime('%Y %m %d').split()
        return (year, str(int(month)), str(int(day))) #remove leading zero's

def main():
    from page.login import LoginPage
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        
        page = browser.new_page()
        page.goto(LOGIN_PAGE)
        
        obj = LoginPage(page)
        obj.fill(TP001)
        obj.confirm()
        print(page.url)
        print(page.title())
        obj = SignupPage(page)
        obj.assert_page()
        obj.fill(TP001)
        obj.confirm()
        page.pause()

        print(page.url)
        #login_obj = obj.go_to_login_page()
        #print(login_obj.url)



if __name__ == "__main__":
    main()