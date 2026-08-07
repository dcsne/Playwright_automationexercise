"""Test Case 4: Logout User
1. Launch browser
2. Navigate to url 'http://automationexercise.com'
3. Verify that home page is visible successfully
4. Click on 'Signup / Login' button
5. Verify 'Login to your account' is visible
6. Enter correct email address and password
7. Click 'login' button
8. Verify that 'Logged in as username' is visible
9. Click 'Logout' button
10. Verify that user is navigated to login page"""

import api.account as api
from page.login import LOGIN_PAGE, LoginPage

def test_logout_customer(create_login_user_fix):
    create_login_user_fix.assert_page
    create_login_user_fix.assert_delete_logout_is_visible
    create_login_user_fix.assert_logged_in_name_shown
    login_page = create_login_user_fix.logout_user()
    login_page.assert_page

    