from datetime import datetime

def assert_expected_page(page, url, title):
    assert page.url == url 
    assert page.title() == title

def assert_element_visible(page, element, label):
    item = page.get_by_role(element, name=label)
    assert item.is_visible()
    return item

def assert_data_qa_element_visible(page, data_qa_label):
    search_str = f'[data-qa="{data_qa_label}"]'
    element = page.locator(search_str)
    assert element.is_visible()
    return element







