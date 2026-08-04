Improvements:

Guard agains missing testdata values. Basic solution: add default response at 'get' method. Elegant solution: create a DEFAULT_CUSTOMER that has all values. If a TP misses fields it will take the fields of the default customer (merge them **)
Move env varibles to env file

Strategy
have an clear selection order for the locator. From robust to brittle
Use the UI test as much as posible only for the part that is under test. If it is possible to setup, teardown and/or check with api, use the api. This is more fast and stable. However - this means that the api set should run before the ui test. 


Difficulties:
impoting the modules. Prevent circular import, loading modules from other folders.

Questions:
Are fixtures executed when parsed as an argument (even when not called)?

in this case, the fixture seemed to be executed:

def test_login_customer_api(page, create_account_fix, test_customer_fix):
    obj = api.Account(test_customer_fix)
    obj.create()
    #homepage = create_account_fix
    #homepage.assert_delete_logout_is_visible()
    #login_page = homepage.logout_user()
    page.goto(LANDING_PAGE)
    homepage = Homepage(page)
    homepage.page.pause()
    login_page = LoginPage(page)
    login_page.page.pause()
    login_page.assert_page()

Quirks of the test website:
- No check on valid e-mail via api (empty string and no @ is accepted)
- Data of birth stored as three seperate values. Easy for the the selection menu's