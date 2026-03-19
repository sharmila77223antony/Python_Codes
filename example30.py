class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        print(self.a+self.b)
    def sub(self):
        print(self.a-self.b)
    def mul(self):
        print(self.a*self.b)
    def div(self):
        print(self.a//self.b)
c1=calculator(12,5)
c1.add()
c2=calculator(34,12)
c2.sub()
c3=calculator(12,5)
c3.mul()
c4=calculator(23,7)
c4.div()
