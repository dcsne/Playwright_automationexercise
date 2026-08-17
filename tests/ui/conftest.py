import pytest

from page.home import Homepage
from page.login import LoginPage
from page.signup import SignupPage
import api.account as api

LANDINGPAGE = 'https://automationexercise.com/'

@pytest.fixture
def login_page_fix(page) -> LoginPage:
    page.goto(LANDINGPAGE)
    homepage = Homepage(page)
    return homepage.go_to_login_page()

@pytest.fixture
def create_login_user_fix(login_page_fix, test_customer_fix) -> Homepage:
    response = api.Account(test_customer_fix).create()
    assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
    login_page_fix.fill_login(test_customer_fix['email'], test_customer_fix['password'])
    homepage = login_page_fix.confirm_login()
    return homepage     

@pytest.fixture
def sign_up_page_fix(login_page_fix, test_customer_fix) -> SignupPage:
    login_page_fix.fill_signup(test_customer_fix['name'], test_customer_fix['email'])
    return login_page_fix.continue_signup()

@pytest.fixture
def create_account_fix(sign_up_page_fix, test_customer_fix) -> Homepage:
    sign_up_page_fix.fill(test_customer_fix)
    account_created_page = sign_up_page_fix.confirm()
    return account_created_page.go_to_homepage()  


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    yield
    if request.node.rep_call.failed:
        page.screenshot(path=f'failure_screenshots/{request.node.name}.png')