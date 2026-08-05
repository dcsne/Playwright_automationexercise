from helper import assert_expected_page

ACCOUNT_DELETED = 'https://automationexercise.com/delete_account'
ACCOUNT_DELETED_TITLE = 'Automation Exercise - Account Created' #this is a bug on the website

from typing import TYPE_CHECKING
from playwright.sync_api import Page

if TYPE_CHECKING:
    from page.home import Homepage
    

class AccountDeleted:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.account_deleted = page.locator('[data-qa="account-deleted"]')
        self.continue_button = page.locator('[data-qa="continue-button"]')


    def go_to_homepage(self) -> 'Homepage':
        from page.home import Homepage
        self.continue_button.click()
        return Homepage(self.page)


    def assert_page(self) -> None:
        assert_expected_page(self.page, ACCOUNT_DELETED, ACCOUNT_DELETED_TITLE)
        self.account_deleted.wait_for(state='visible')
        assert self.account_deleted.is_visible()