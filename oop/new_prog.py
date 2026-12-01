
#getter
class Product:
    def __init__(self,price):
        self.price = price
        
        @property
        def price(self):
            return self._price
#setter

        @price.setter
        def price(self,value):
            if value>0:
                self._price=value 
            else:
                print("price must be grate than 0")
                
product = Product(23000)
print(product.price)

product.price(60000)

        memory management -- reference countng ,how python manage  memory .
        pythoon is multi thread or single thread
        