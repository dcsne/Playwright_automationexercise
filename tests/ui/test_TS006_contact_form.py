"""Test Case 6: Contact Us Form
1. Launch browser
2. Navigate to url 'http://automationexercise.com'
3. Verify that home page is visible successfully
4. Click on 'Contact Us' button
5. Verify 'GET IN TOUCH' is visible
6. Enter name, email, subject and message
7. Upload file
8. Click 'Submit' button
9. Click OK button
10. Verify success message 'Success! Your details have been submitted successfully.' is visible
11. Click 'Home' button and verify that landed to home page successfully"""

from page.home import Homepage, LANDING_PAGE
from page.contact import ContactUsPage, CONTACT_US_URL

SUBJECT = 'Question about this product'
MESSAGE = 'What about this product?'

def test_contact_form_no_file(page, test_customer_fix):
    page.goto(LANDING_PAGE)
    homepage = Homepage(page)
    homepage.assert_page()
    contact_page = homepage.go_to_contact_page()
    contact_page.assert_page()
    contact_page.fill_contact_form(test_customer_fix['name'], test_customer_fix['email'], SUBJECT, MESSAGE)
    contact_page.submit_form()
    contact_page.assert_success_msg()
    homepage = contact_page.go_to_homepage()
    
    homepage.assert_page()

def test_contact_form_with_file(page, test_customer_fix):
    page.goto(CONTACT_US_URL)
    contact_page = ContactUsPage(page)
    contact_page.assert_page()
    contact_page.fill_contact_form(test_customer_fix['name'], test_customer_fix['email'], SUBJECT, MESSAGE)
    contact_page.select_file('tests/data/photo.jpg') 
    
    contact_page.submit_form()
    contact_page.assert_success_msg()
    homepage = contact_page.go_to_homepage()
    
    homepage.assert_page()

    