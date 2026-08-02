"""Test Case 1: Register User
/1. Launch browser
/2. Navigate to url 'http://automationexercise.com'
/3. Verify that home page is visible successfully
/4. Click on 'Signup / Login' button
/5. Verify 'New User Signup!' is visible
/6. Enter name and email address
/7. Click 'Signup' button
/8. Verify that 'ENTER ACCOUNT INFORMATION' is visible
/9. Fill details: Title, Name, Email, Password, Date of birth
/10. Select checkbox 'Sign up for our newsletter!'
/11. Select checkbox 'Receive special offers from our partners!'
/12. Fill details: First name, Last name, Company, Address, Address2, Country, State, City, Zipcode, Mobile Number
/13. Click 'Create Account button'
/14. Verify that 'ACCOUNT CREATED!' is visible
/15. Click 'Continue' button
/16. Verify that 'Logged in as username' is visible
/17. Click 'Delete Account' button
/18. Verify that 'ACCOUNT DELETED!' is visible and click 'Continue' button"""

from playwright.sync_api import sync_playwright
from page.home import Homepage
from tests.data.customers import *

LANDINGPAGE = 'https://automationexercise.com/'
HEADLESS = True


with sync_playwright() as p:
    
    browser = p.chromium.launch(headless=HEADLESS)
    test_customer = TPRANDOM    
    page = browser.new_page()
    page.goto(LANDINGPAGE)

    homepage = Homepage(page)
    homepage.assert_page()
    login_page = homepage.go_to_login_page()
    
    login_page.assert_page()
    login_page.fill_signup(test_customer['name'], test_customer['email'])
    sign_up_page = login_page.continue_signup()

    sign_up_page.assert_page()
    sign_up_page.fill(test_customer)
    account_created_page = sign_up_page.confirm()
    
    account_created_page.assert_page()
    homepage = account_created_page.go_to_homepage()
    
    homepage.assert_delete_is_visible()
    homepage.assert_logged_in_name_shown(test_customer['name'])
    delete_account_page = homepage.delete_user_account()
    
    delete_account_page.assert_page()
    homepage = delete_account_page.go_to_homepage()


    browser.close()