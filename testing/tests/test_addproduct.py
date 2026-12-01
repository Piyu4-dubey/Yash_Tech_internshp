from product_add import add_products_to_cart


def test_add_product():
    test_cart = ["laptop", "keyboard"]
    item_to_addcart = "Mouse"

    result = add_products_to_cart(test_cart, item_to_addcart)

    assert result == ["laptop", "keyboard", "Mouse"]
    assert len(result) != 4
    
    