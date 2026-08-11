import api.account as api
from time import sleep

def test_create_account(test_customer_fix):
    try:
        response = api.Account(test_customer_fix).create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        assert response['message'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_MSG
    finally:
        api.Account(test_customer_fix).delete()

def test_create_invalid_account(test_customer_fix):
    test_customer_fix['last_name'] = None
    response = api.Account(test_customer_fix).create()
    assert response['responseCode'] == api.CREATE_ACCOUNT_BAD_REQUEST_CODE
    assert response['message'] == api.CREATE_ACCOUNT_BAD_REQUEST_LASTNAME_MSG

def test_verify_user(test_customer_fix):
    try:
        response = api.Account(test_customer_fix).create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        response = api.Account(test_customer_fix).verify()
        assert response['responseCode'] == api.VERIFY_ACCOUNT_SUCCESS_RESPONSE_CODE
        assert response['message'] == api.VERIFY_ACCOUNT_SUCCESS_RESPONSE_MSG
    finally:
        api.Account(test_customer_fix).delete()

def test_verify_user_not_found(test_customer_fix):
        response = api.Account(test_customer_fix).verify() #no user created
        assert response['responseCode'] == api.VERIFY_ACCOUNT_NOT_FOUND_CODE
        assert response['message'] == api.VERIFY_ACCOUNT_NOT_FOUND_MSG

def test_verify_user_invalid(test_customer_fix):
    try:
        correct_email = None
        customer = api.Account(test_customer_fix)
        response = customer.create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        correct_email = customer.tp_customer['email']
        customer.tp_customer['email'] = None
        response = customer.verify()
        assert response['responseCode'] == api.VERIFY_ACCOUNT_BAD_REQUEST_CODE
        assert response['message'] == api.VERIFY_ACCOUNT_BAD_REQUEST_MSG
    finally:
        if correct_email:
            customer.tp_customer['email'] = correct_email
        response = api.Account(test_customer_fix).delete_safe()
        if response is None:
            print('Failed to delete the account Possible bot-check page.')

def test_delete_account(test_customer_fix):
    customer = api.Account(test_customer_fix)
    response = customer.create()
    assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
    response = customer.delete()
    assert response['responseCode'] == api.DELETE_ACCOUNT_SUCCESS_RESPONSE_CODE
    assert response['message'] == api.DELETE_ACCOUNT_SUCCESS_RESPONSE_MSG
    response = customer.verify()
    assert response['responseCode'] == api.VERIFY_ACCOUNT_NOT_FOUND_CODE

def test_delete_account_invalid_password(test_customer_fix):
    try:
        correct_password = None
        customer = api.Account(test_customer_fix)
        response = customer.create()
        assert response['responseCode'] == api.CREATE_ACCOUNT_SUCCESS_RESPONSE_CODE
        correct_password = customer.tp_customer['password']
        customer.tp_customer['password'] = 'INVALID_PASSWORD'
        response = customer.delete()
        assert response['responseCode'] == api.DELETE_ACCOUNT_NOT_FOUND_RESPONSE_CODE
        assert response['message'] == api.DELETE_ACCOUNT_NOT_FOUND_MSG
    finally:
        if correct_password:
            customer.tp_customer['password'] = correct_password
        response = customer.delete_safe()
        if response is None:
            print('Failed to delete the account Possible bot-check page.')

        







