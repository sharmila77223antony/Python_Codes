import cmath
n=eval(input("Enter a complex number:"))
sqrt=cmath.sqrt(n)
print('The square root of {0} is {1:0.2f}+{2:0.2f}j'.format(n,sqrt.real,sqrt.imag))
