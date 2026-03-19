class employee():
    def __init__(self,nal,sal):
        self.name=name
        self.sal=sal

class manager(employee):
    def __init__(self,name,sal,dept):
        super().__init__(name,sal)
        self.dept=dept

    def display(self):
        print(self.name,self.sal,self.dept)

name=input("Enter name:")
sal=int(input("Enter salary:"))
dept=input("Enter department:")
m=manager(name,sal,dept)
m.display()
        
