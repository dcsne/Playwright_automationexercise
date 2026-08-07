"""Test Case 3: Login User with incorrect email and password
1. Launch browser
2. Navigate to url 'http://automationexercise.com'
3. Verify that home page is visible successfully
4. Click on 'Signup / Login' button
5. Verify 'Login to your account' is visible
6. Enter incorrect email address and password
7. Click 'login' button
8. Verify error 'Your email or password is incorrect!' is visible"""

import api.account as api
from page.login import LOGIN_PAGE, LoginPage

def test_login_incorrect_password(page, test_customer_fix):
    try:
        response = api.Account(test_customer_fix).create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        page.goto(LOGIN_PAGE)
        login_page = LoginPage(page)
        login_page.assert_page()
        login_page.fill_login(test_customer_fix['email'], 'INVALID')
        login_page.confirm_login()
        login_page.assert_incorrect_password_msg()
    finally:
        api.Account(test_customer_fix).delete()
