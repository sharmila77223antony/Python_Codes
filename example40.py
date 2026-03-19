#super keyword -> used to call parent class method
class A():
    def __init__(self):
        print("A")
    def display(self):
        print("Class A")

class B():
    def __init__(self):
        super().__init__()
        print("B")
    def display(self):
        print("Class B")

class C(B,A):
    def __init__(self):
        super().__init__()
        print("C")
    def display(self):
        print("Class B")
clsa=C()
