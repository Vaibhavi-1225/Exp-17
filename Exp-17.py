class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price

class Cart:
    def __init__(self):
        self.items=[]

    def add_item(self,product):
        self.items.append(product)

    def total(self):
        s=0
        for i in self.items:
            s+=i.price
        return s

p1=Product("Book",200)
p2=Product("Pen",20)

cart=Cart()
cart.add_item(p1)
cart.add_item(p2)

print("Total:",cart.total())