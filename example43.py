class shape():
    def area(self):
        return 0

class rect(shape):
    def area(self,l,b):
        return l*b

s1=rect()
print(s1.area(12,3))


class shape():
    def area(self):
        return 0

class rect(shape):
    def area(self):
        l=int(input("Enter length:"))
        b=int(input("Enter breadth:"))
        return (l*b)

r=rect()
print(r.area())
