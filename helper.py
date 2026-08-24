from datetime import datetime
from requests import request, Response, JSONDecodeError
from playwright.sync_api import Page, Locator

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

def get_aswift_locators(page: Page) -> list[Locator]:
        """In some cases an overlay banner is shown. This method create a list with locators of multiple iFrames."""
        aswift = []
        nr_aswift_frames = page.locator('iframe[name^="aswift_"]').count()
        for i in range(nr_aswift_frames):
            aswift.append(page.frame_locator('iframe[name^="aswift_"]').nth(i).get_by_role('button', name='Close Ad'))
        return aswift

def close_banner(page: Page) -> bool:
    """Checks if a banner is shown and will try to close it. Retrun True if banner found & closed"""
    aswift = get_aswift_locators(page)
    for banner in aswift:
        if banner.is_visible():
            banner.click()
            banner.wait_for(state="hidden")
            assert not banner.is_visible()
            print('Banner found & closed')
            print(page.url)
            return True
    print('No banner found')
    return False




