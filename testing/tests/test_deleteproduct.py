from products.product_delete import delete_items
import pytest

def test_product_delete():
    product_to_delete = [{"laptop"}]
    test_cart = [{"laptop":2000},{"mouse":4500},{"keyboard":8900}]
    result =  delete_items(test_cart,product_to_delete)

