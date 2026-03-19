#a=float(input("Enter side1:"))
#b=float(input("Enter side2:"))
#c=float(input("Enter side3:"))
#s=(a+b+c)/2
#area=(s*(s-a)*(s-b)*(s-c))**0.5
#print('Area of rectangle %0.2f'%area)
def triangle_area(a,b,c):
    s=(a+b+c)/2
    area=(s*(s-a)*(s-b)*(s-c))**0.5
    return area
a=float(input("Enter side1:"))
b=float(input("Enter side2:"))
c=float(input("Enter side3:"))
res=triangle_area(a,b,c)
print('Area of triangle %0.2f'%res)
