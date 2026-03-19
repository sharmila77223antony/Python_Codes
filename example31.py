#instance variable
class phone():
    def __init__(self,brand,price,ctype):
        #self keyword refered as instance variable
        #this create a different variable for different object
        self.brand=brand
        
        self.price=price
        self.ctype=ctype
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("Charger Type:",self.ctype)
a=input("Enter a Brand of the phone:")
b=int(input("Enter a phone price:"))
c=input("Enter a Charger Type of the mobile:")
samsung=phone(a,b,c)
samsung.display()
redme=phone("redme","15000","c-type")
redme.display()
