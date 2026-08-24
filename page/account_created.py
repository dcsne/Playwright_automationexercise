from helper import assert_expected_page, close_banner
from playwright.sync_api import Page
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from page.home import Homepage

ACCOUNT_CREATED = 'https://automationexercise.com/account_created'
ACCOUNT_CREATED_TITLE = 'Automation Exercise - Account Created'


class AccountCreated:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.account_created = page.locator('[data-qa="account-created"]')
        self.continue_button = page.locator('[data-qa="continue-button"]')

    def go_to_homepage(self) -> 'Homepage':
        from page.home import Homepage
        self.continue_button.click()
        close_banner(self.page)
        return Homepage(self.page)

    def assert_page(self) -> None:
        assert_expected_page(self.page, ACCOUNT_CREATED, ACCOUNT_CREATED_TITLE)
        self.account_created.wait_for(state='visible')
        assert self.account_created.is_visible()