import requests
from helper import convert_datetime, safe_json_parser
from copy import copy
from time import sleep

CREATE_ACCOUNT_URL = 'https://automationexercise.com/api/createAccount'
CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE = 201
CREATE_ACCOUNT_SUCCESS_RESPONSE_MSG = 'User created!'
CREATE_ACCOUNT_BAD_REQUEST_CODE = 400
CREATE_ACCOUNT_BAD_REQUEST_LASTNAME_MSG = 'Bad request, lastname parameter is missing in POST request.'

VERIFY_ACCOUNT_URL =  'https://automationexercise.com/api/verifyLogin'
VERIFY_ACCOUNT_SUCCESS_RESPONSE_CODE = 200
VERIFY_ACCOUNT_SUCCESS_RESPONSE_MSG = 'User exists!'
VERIFY_ACCOUNT_NOT_FOUND_CODE = 404
VERIFY_ACCOUNT_NOT_FOUND_MSG = 'User not found!'
VERIFY_ACCOUNT_BAD_REQUEST_CODE = 400
VERIFY_ACCOUNT_BAD_REQUEST_MSG = 'Bad request, email or password parameter is missing in POST request.'

DELETE_ACCOUNT_URL = 'https://automationexercise.com/api/deleteAccount'
DELETE_ACCOUNT_SUCCESS_RESPONSE_CODE = 200
DELETE_ACCOUNT_SUCCESS_RESPONSE_MSG = 'Account deleted!'
DELETE_ACCOUNT_NOT_FOUND_RESPONSE_CODE = 404
DELETE_ACCOUNT_NOT_FOUND_MSG = 'Account not found!'

class Account():
    def __init__(self, tp_customer: dict):
        self.tp_customer = copy(tp_customer)

    def create(self) -> dict:
        year, month, day = convert_datetime(self.tp_customer['date_of_birth'])
        title = ''
        gender = self.tp_customer.get('gender')
        if gender == 'm':
            title ='Mr'
        elif gender == 'f':
            title = 'Mrs'

        response = requests.post(CREATE_ACCOUNT_URL,
            data={
                'name': self.tp_customer['name'],
                'email': self.tp_customer['email'],
                'password': self.tp_customer['password'],
                'title': title,
                'birth_date': day,
                'birth_month': month,
                'birth_year': year,
                'firstname': self.tp_customer['first_name'], 
                'lastname': self.tp_customer['last_name'], 
                'company': '', 
                'address1': self.tp_customer['address'], 
                'address2': '', 
                'country': self.tp_customer['country'], 
                'zipcode': self.tp_customer['zipcode'], 
                'state': self.tp_customer['state'], 
                'city': self.tp_customer['city'], 
                'mobile_number': self.tp_customer['mobile']
            }
        )
        return safe_json_parser(response)
    
    def verify(self) -> dict:
        response = requests.post(VERIFY_ACCOUNT_URL,
        data={
                'email': self.tp_customer['email'],
                'password': self.tp_customer['password'],
            }
        )
        return safe_json_parser(response)

    def delete(self) -> dict:
        response = requests.delete(DELETE_ACCOUNT_URL,
        data={
                'email': self.tp_customer['email'],
                'password': self.tp_customer['password'],
            }
        )        
        return safe_json_parser(response)

    def delete_safe(self) -> dict | None:
        """Cleaning up the test accounts hit sometimes a bot-prevention page. This method will try twice with 
        increased sleep time. When it still fails, it returns None, so the test will not be affected."""
        wait_time = 1
        attempt = 1
        while attempt <= 2:
            try:
                sleep(wait_time)
                response = self.delete()
            except requests.JSONDecodeError:
                wait_time = 20
                attempt += 1
                continue
            return response
        return None






if __name__ == "__main__":
    pass


    

    
