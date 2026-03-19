#instance method
#Method using self keyword for denote the variable
class laptop:
    chartype="C type"
    def __init__(self):
        self.brand=""
        self.price=34
    def setprice(self,price):
        self.price=price

    def getprice(self):
        print(self.price)
hp=laptop()
hp.setprice("20000")
hp.getprice()
