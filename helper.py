from datetime import datetime

def assert_expected_page(page, url, title):
    assert page.url == url 
    assert page.title() == title

def convert_datetime(yyymmdd: str) -> tuple[str, str, str]:
    """Convert a date so the selector can select the correct value"""
    date = datetime.strptime(yyymmdd, '%Y%m%d')
    year, month, day = date.strftime('%Y %m %d').split()
    return (year, str(int(month)), str(int(day))) #remove leading zero's





