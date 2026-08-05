from datetime import datetime
from requests import request, JSONDecodeError

def assert_expected_page(page, url, title):
    assert page.url == url 
    assert page.title() == title

def convert_datetime(yyymmdd: str) -> tuple[str, str, str]:
    """Convert a date so the selector can select the correct value"""
    date = datetime.strptime(yyymmdd, '%Y%m%d')
    year, month, day = date.strftime('%Y %m %d').split()
    return (year, str(int(month)), str(int(day))) #remove leading zero's

def safe_json_parser(response) -> dict: #what type notation?
    """In some cases an api-call hits a bot-check page. In this case no json is returned."""
    try:
        result = response.json()
    except JSONDecodeError:
        raise ValueError('Unable to parse response from API. Possible bot-check page?. ')
    return result




