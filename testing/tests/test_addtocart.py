import pytest
from  product_add import add_products_to_cart, cart

def test_add_to_cart():
    assert add_products_to_cart(cart,"mouse")