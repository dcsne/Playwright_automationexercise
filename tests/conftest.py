import pytest
from tests.data.customers import tp_random_email 

@pytest.fixture
def test_customer_fix() -> dict:
    return tp_random_email()