"""Test Case 2: Login User with correct email and password
1. Launch browser
2. Navigate to url 'http://automationexercise.com'
3. Verify that home page is visible successfully
4. Click on 'Signup / Login' button
5. Verify 'Login to your account' is visible
6. Enter correct email address and password
7. Click 'login' button
8. Verify that 'Logged in as username' is visible
9. Click 'Delete Account' button
10. Verify that 'ACCOUNT DELETED!' is visible"""

import api.account as api
from page.login import LOGIN_PAGE, LoginPage




def test_login_customer(page, test_customer_fix):
    response = api.Account(test_customer_fix).create()
    assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
    page.goto(LOGIN_PAGE)
    login_page = LoginPage(page)
    login_page.assert_page()
    login_page.fill_login(test_customer_fix['email'], test_customer_fix['password'])    
    homepage = login_page.confirm_login()
    homepage.assert_delete_logout_is_visible()
    homepage.assert_logged_in_name_shown(test_customer_fix['name'])
    delete_page = homepage.delete_user_account()
    delete_page.assert_page()



    