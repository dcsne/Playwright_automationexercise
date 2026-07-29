import pytest
from test_data import tp_random_email 

from page.home import Homepage
from page.login import LoginPage
from page.signup import SignupPage

LANDINGPAGE = 'https://automationexercise.com/'


@pytest.fixture
def test_customer_fix() -> dict:
    return tp_random_email()

@pytest.fixture
def login_page_fix(page) -> LoginPage:
    page.goto(LANDINGPAGE)
    homepage = Homepage(page)
    return homepage.go_to_login_page()

@pytest.fixture
def sign_up_page_fix(login_page_fix, test_customer_fix) -> SignupPage:
    login_page_fix.fill_signup(test_customer_fix['name'], test_customer_fix['email'])
    return login_page_fix.continue_signup()

@pytest.fixture
def create_account_fix(sign_up_page_fix, test_customer_fix) -> Homepage:
    sign_up_page_fix.fill(test_customer_fix)
    account_created_page = sign_up_page_fix.confirm()
    return account_created_page.go_to_homepage()  


def test_homepage(page):
    page.goto(LANDINGPAGE)
    homepage = Homepage(page)
    homepage.assert_page()

def test_login_page(login_page_fix, test_customer_fix):
    login_page_fix.assert_page()
    login_page_fix.fill_signup(test_customer_fix['name'], test_customer_fix['email'])
    sign_up_page = login_page_fix.continue_signup()
    sign_up_page.assert_page()

def test_signup(sign_up_page_fix, test_customer_fix):
    homepage = None
    try:
        sign_up_page_fix.assert_page()
        sign_up_page_fix.fill(test_customer_fix)
        account_created_page = sign_up_page_fix.confirm()    
        account_created_page.assert_page()
        homepage = account_created_page.go_to_homepage()    
        homepage.assert_delete_is_visible()
        homepage.assert_logged_in_name_shown(test_customer_fix['name'])
    finally: 
        if homepage:
            try:
                homepage.delete_user_account()
            except Exception:
                pass


def test_delete_account(create_account_fix):
    create_account_fix.assert_delete_is_visible()
    delete_account_page = create_account_fix.delete_user_account()
    delete_account_page.assert_page()

    



