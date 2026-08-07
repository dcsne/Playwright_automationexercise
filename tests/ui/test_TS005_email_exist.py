"""Test Case 5: Register User with existing email
1. Launch browser
2. Navigate to url 'http://automationexercise.com'
3. Verify that home page is visible successfully
4. Click on 'Signup / Login' button
5. Verify 'New User Signup!' is visible
6. Enter name and already registered email address
7. Click 'Signup' button
8. Verify error 'Email Address already exist!' is visible"""


import api.account as api
from page.login import LOGIN_PAGE, LoginPage

def test_sign_up_existing_email(page, test_customer_fix):
    try:
        response = api.Account(test_customer_fix).create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        page.goto(LOGIN_PAGE)
        login_page = LoginPage(page)
        login_page.assert_page()
        login_page.fill_signup(test_customer_fix['name'], test_customer_fix['email'])
        login_page.continue_signup()
        login_page.assert_email_exist_msg()
    finally:
        api.Account(test_customer_fix).delete()