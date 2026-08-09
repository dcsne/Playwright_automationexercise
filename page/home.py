from helper import assert_expected_page
from playwright.sync_api import Locator, Page
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from page.login import LoginPage
    from page.delete_account import AccountDeleted
    from page.contact import ContactUsPage


LANDING_PAGE = 'https://automationexercise.com/'
LANDING_PAGE_TITLE = 'Automation Exercise'


class Homepage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.features_items = self.page.get_by_role('heading', name='Features Items')
        self.sign_up = self.page.get_by_role('link', name='Signup / Login')        
        self.delete_account = self.page.get_by_role('link', name='Delete Account')
        self.logout = self.page.get_by_role('link', name='Logout')
        self.contact_lnk = self.page.get_by_role('link', name='Contact us')
        
    def locate_logged_in_as(self, name: str) -> Locator:
        logged_in_as_name = f'Logged in as {name}'
        return self.page.get_by_text(logged_in_as_name)
        
    def go_to_login_page(self) -> 'LoginPage':
        from page.login import LoginPage
        self.sign_up.click()
        return LoginPage(self.page)

    def go_to_contact_page(self) -> 'ContactUsPage':
        from page.contact import ContactUsPage
        self.contact_lnk.click()
        return ContactUsPage(self.page)
    
    def delete_user_account(self) -> 'AccountDeleted':
        from page.delete_account import AccountDeleted
        self.delete_account.click()
        return AccountDeleted(self.page)
    
    def logout_user(self) -> 'LoginPage':         
        from page.login import LoginPage
        self.logout.click()
        return LoginPage(self.page)

    def assert_page(self) -> None:
        assert_expected_page(self.page, LANDING_PAGE, LANDING_PAGE_TITLE)
        self.features_items.wait_for(state='visible')
        self.sign_up.wait_for(state='visible')
        assert self.features_items.is_visible()
        assert self.sign_up.is_visible()

    def assert_logged_in_name_shown(self, name: str) -> None:
        logged_in = self.locate_logged_in_as(name)
        logged_in.wait_for(state='visible')
        assert logged_in.is_visible()

    def assert_delete_logout_is_visible(self) -> None:
        self.delete_account.wait_for(state='visible')
        self.logout.wait_for(state='visible')
        assert self.delete_account.is_visible()
        assert self.logout.is_visible()



    

        
        
       

    
def main():
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        page = browser.new_page()
        page.goto(LANDING_PAGE)
        
        obj = Homepage(page)
        obj.assert_page()

        print(page.url)
        login_obj = obj.go_to_login_page()
        print(login_obj.url)



if __name__ == "__main__":
    main()

