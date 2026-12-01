cart = {{"laptop":2000},{"mouse":4500},{"keyboard":8900}}
user_input = input("enter product name to delete:\t\t1.Laptop\n2.mouse\n3.keyboard")
def delete_items(cart,user_input):
    if cart.values() == user_input:
        name =user_input
        del name

print(cart)    
        
        
    