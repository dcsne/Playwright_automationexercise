from random import randint
from copy import copy

def random_email():
    return 'test_' + str(randint(0,999999999)) + '@hotmail.nl'

def test_person_random_email() -> dict:
    tp = copy(TP001)
    tp['email'] = random_email()


TP001 = {   'name': 'Last_name',
            'gender': 'f',
            'email': 'test2eees733d59d@hotmail.com',
            'password': 'qwerty90',
            'first_name': 'Dennis',
            'last_name': 'Tester',
            'address' : 'Street 45',
            'country': 'Canada',
            'state': 'n/a',
            'city': 'Toronto',
            'zipcode': '2390',
            'mobile': '06-4447000',
            'date_of_birth': '19900210'}

TPRANDOM = {   'name': 'Last',
            'gender': 'f',
            'email': random_email(),
            'password': 'qwerty90',
            'first_name': 'Dennis',
            'last_name': 'Tester',
            'address' : 'Street 45',
            'country': 'Canada',
            'state': 'n/a',
            'city': 'Toronto',
            'zipcode': '2390',
            'mobile': '06-4447000',
            'date_of_birth': '19901209'}

def tp_random_email() -> dict:
    tp = copy(TP001)
    tp['email'] = random_email()
    return tp

