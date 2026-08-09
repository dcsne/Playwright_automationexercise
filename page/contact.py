from helper import assert_expected_page
from typing import TYPE_CHECKING
from playwright.sync_api import Page

CONTACT_US_URL = 'https://automationexercise.com/contact_us'
CONTACT_US_TITLE = 'Automation Exercise - Contact Us' 

if TYPE_CHECKING:
    from page.home import Homepage

    
class ContactUsPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.get_in_touch_hdr = page.get_by_role('heading', name='Get in Touch') 
        self.name_fld = page.locator('[data-qa="name"]')
        self.email_fld = page.locator('[data-qa="email"]')
        self.name_fld = page.locator('[data-qa="name"]')
        self.subject_fld = page.locator('[data-qa="subject"]')
        self.message_fld = page.locator('[data-qa="message"]')       
        self.upload_file = page.locator('input[name="upload_file"]')
        self.submit_btn = page.locator('[data-qa="submit-button"]')
        self.success_msg = page.locator('.status.alert.alert-success')
        self.success_home_btn = page.locator('.btn.btn-success') #page.get_by_role('button', name='Home')

    def go_to_homepage(self) -> 'Homepage':
        from page.home import Homepage
        self.success_home_btn.click()     
        return Homepage(self.page)

    def submit_form(self) -> None:
        self.page.on('dialog', lambda dialog: dialog.accept())
        self.submit_btn.click()

    def fill_contact_form(self, name: str, email: str, subject: str, message: str) -> None:
        self.name_fld.fill(name)
        self.email_fld.fill(email)
        self.subject_fld.fill(subject)
        self.message_fld.fill(message)

    def select_file(self, file_path: str):
        self.upload_file.set_input_files(file_path)

    def assert_page(self) -> None:
        assert_expected_page(self.page, CONTACT_US_URL, CONTACT_US_TITLE)
        self.get_in_touch_hdr.wait_for(state='visible')
        assert self.get_in_touch_hdr.is_visible()

    def assert_success_msg(self) -> None:
        self.success_msg.wait_for(state='visible')
        assert self.success_msg.is_visible()
