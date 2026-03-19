#hierarchial inheritance
class dad():
    def money(self):
        print("Dad's money")

class son1(dad):
    pass
    
class son2(dad):
    pass

class son3(dad):
    pass

s1=son2()
s1.money()
    
