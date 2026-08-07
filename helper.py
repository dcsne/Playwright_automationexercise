from datetime import datetime
from requests import request, Response, JSONDecodeError
from playwright.sync_api import Page

def assert_expected_page(page: Page, url: str, title: str):
    page.wait_for_load_state('domcontentloaded')
    assert page.url == url 
    assert page.title() == title

def convert_datetime(yyymmdd: str) -> tuple[str, str, str]:
    """Convert a date so the selector can select the correct value"""
    date = datetime.strptime(yyymmdd, '%Y%m%d')
    year, month, day = date.strftime('%Y %m %d').split()
    return (year, str(int(month)), str(int(day))) #remove leading zero's

def safe_json_parser(response: Response) -> dict: 
    """In some cases an api-call hits a bot-check page. In this case no json is returned."""
    try:
        result = response.json()
    except JSONDecodeError:
        raise ValueError('Unable to parse response from API. Possible bot-check page?. ')
    return result




