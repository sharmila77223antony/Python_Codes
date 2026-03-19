#class variable
class phone:
    ctype="C-Type"#when we need unchangable value
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("Charger Type:",self.ctype)
phone.ctype="B-Type"#using class name define the unchangable value
samsung=phone("samsung","15000")
samsung.display()
r=phone("realme","12000")
r.display()
google=phone("Google","20000")
google.display()
