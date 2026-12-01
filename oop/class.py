class product:
    def __init__(self,product_name,product_id):
        self.name = product_name
        self.id  = product_id
        
headphone = product("headphones",101)
print(headphone.id)
print(headphone.__dict__)
headphone.__dict__["price"] = 2300
print(headphone.__dict__)

#variables
#1.static variavle
class products():
    price = 2300
    def __init__(self,product_name,product_id):
        self.name = product_name
        self.id = product_id
    
        
print(products.price) 