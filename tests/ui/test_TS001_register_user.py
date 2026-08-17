from page.home import Homepage
from page.login import LoginPage, LOGIN_PAGE
import api.account as api

LANDINGPAGE = 'https://automationexercise.com/'

def test_homepage(page):
    page.goto(LANDINGPAGE)
    homepage = Homepage(page)
    homepage.assert_page()

def test_login_page(login_page_fix, test_customer_fix):
    login_page_fix.assert_page()
    login_page_fix.fill_signup(test_customer_fix['name'], test_customer_fix['email'])
    sign_up_page = login_page_fix.continue_signup()
    sign_up_page.assert_page()

def test_signup_process(sign_up_page_fix, test_customer_fix):
    homepage = None
    try:
        sign_up_page_fix.assert_page()
        sign_up_page_fix.fill(test_customer_fix)
        account_created_page = sign_up_page_fix.confirm()    
        account_created_page.assert_page()
        response = api.Account(test_customer_fix).verify()
        assert response['responseCode'] == api.VERIFY_ACCOUNT_SUCCESS_RESPONSE_CODE
        homepage = account_created_page.go_to_homepage()    
        homepage.assert_delete_logout_is_visible()
        homepage.assert_logged_in_name_shown(test_customer_fix['name'])
    finally: 
        api.Account(test_customer_fix).delete()

def test_delete_account(create_login_user_fix):
    create_login_user_fix.assert_page
    create_login_user_fix.assert_delete_logout_is_visible
    delete_account_page = create_login_user_fix.delete_user_account()
    assert False #i let the test fail to test the screenshot fucntion
    delete_account_page.assert_page()

    



