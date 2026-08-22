import api.products as api

def test_get_product_list():
    nr_products = 34
    product_1 = {'id': 1, 'name': 'Blue Top', 'price': 'Rs. 500', 'brand': 'Polo', 'category': {'usertype': {'usertype': 'Women'}, 'category': 'Tops'}}
    response = api.request_product_list()
    assert response['responseCode'] == api.PRODUCT_LIST_SUCCESS_RESPONSE_CODE
    assert len(response['products']) == nr_products
    assert api.select_product(response, 1) == product_1

def test_get_brand_list():
    madame = [{'id': 3, 'brand': 'Madame'}, {'id': 4, 'brand': 'Madame'}, {'id': 7, 'brand': 'Madame'}, {'id': 38, 'brand': 'Madame'}, {'id': 41, 'brand': 'Madame'}]
    response = api.request_brand_list()  
    assert response['responseCode'] == api.BRAND_LIST_SUCCESS_RESPONSE_CODE
    assert api.search_brand(response, 'Madame') == madame