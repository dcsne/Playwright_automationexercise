
import requests
from helper import safe_json_parser


PRODUCT_LIST_URL = 'https://automationexercise.com/api/productsList'
PRODUCT_LIST_SUCCESS_RESPONSE_CODE = 200
BRAND_LIST_URL = 'https://automationexercise.com/api/brandsList'
BRAND_LIST_SUCCESS_RESPONSE_CODE = 200



def request_product_list() -> dict:
    response = requests.get(PRODUCT_LIST_URL)
    return safe_json_parser(response)

def select_product(response_product_list: dict, id: int) -> dict | None:
    for item in response_product_list['products']:
        if item['id'] == id:
            return item
    print('Product not found')
    return None


def request_brand_list() -> dict:
    response = requests.get(BRAND_LIST_URL)
    return safe_json_parser(response)

def search_brand(response_brand_list: dict, name_brand: str) -> list:
    products = []
    for item in response_brand_list['brands']:
        if item['brand'] == name_brand:
            products.append(item)
    return products



if __name__ == "__main__":
    import pprint
    obj = Brands()
    response = obj.brand_list()
    pprint.pprint(response)
    found_items = obj.search_brand(response, 'Madame')
    print(found_items)
    

    

