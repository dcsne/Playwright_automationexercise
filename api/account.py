import requests
from helper import convert_datetime
from copy import copy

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
        return response.json()
    
    def verify(self) -> dict:
        response = requests.post(VERIFY_ACCOUNT_URL,
        data={
                'email': self.tp_customer['email'],
                'password': self.tp_customer['password'],
            }
        )
        return response.json()

    def delete(self) -> dict:
        response = requests.delete(DELETE_ACCOUNT_URL,
        data={
                'email': self.tp_customer['email'],
                'password': self.tp_customer['password'],
            }
        )
        print(response.status_code)
        print(response.text)
        return response.json()




if __name__ == "__main__":
    from tests.data.customers import tp_random_email

    tp_customer = tp_random_email()
    try:
        obj = Account(tp_customer)
        
        result = obj.create()
        print(result)
        result = obj.verify()
        print(result)



        
    finally:
        result = obj.delete()
        print(result)


    #obj.assert_response(result, 200, 'Account deleted!')


    

    
