class laptop:
    chartype="C type"
    def __init__(self):
        self.brand=""
        self.price=34
    def setprice(self,price):
        self.price=price

    def getprice(self):
        print(self.price)

    @classmethod
    def setCharType(cls):
        cls.chartype="B-type"
        print("Char Type changed to B")

    @staticmethod
    def info():
        print("This is laptop class")
hp=laptop()
hp.setprice("20000")
hp.getprice()
laptop.setCharType()
hp.info()
