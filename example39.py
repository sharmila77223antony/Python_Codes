#hyprid inheritance -> combination of multilevel,multiple,simple,hierarchial inheritance
class dad():
    def money(self):
        print("Dad's money")

class land():
    def important(self):
        print("Important land")

class son1(dad,land):
    pass
    
class son2(dad):
    pass

class son3(dad):
    pass

s1=son2()
s1.money()
