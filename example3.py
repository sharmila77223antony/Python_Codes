#import cmath
#a=int(input("enter a value:"))
#b=int(input("Enter b value:"))
#c=int(input("Enter c value:"))
#d=(b**2)+(4*a*c)
#sol1=(-b-cmath.sqrt(d))/(2*a)
#sol2=(-b+cmath.sqrt(d))/(2*a)
#print('The solutions are {0} and {1}'.format(sol1,sol2))
import cmath
def quanratic_equation(a,b,c):
    d=(b**2)+(4*a*c)
    sol1=(-b-cmath.sqrt(d))/(2*a)
    sol2=(-b+cmath.sqrt(d))/(2*a)
    print('the solutions are {0} and {1}'.format(sol1,sol2))
a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=int(input("Enter c value:"))
quanratic_equation(a,b,c)
