class teacher:
    def __init__(self,name,rno):
        self.name=name
        self.rno=rno
    def display(self):
        print("Name:",self.name)
        print("Roll no:",self.rno)
t1=teacher("sharmi","3")
t2=teacher("antony","1")
t2.display()
t1.display()
