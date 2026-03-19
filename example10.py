n=int(input("Enter a year:"))
if n%4==0 and n%100!=0:
    print('{0} is leap year'.format(n))
elif n%400==0 and n%100==0:
    print('{0} is leap year'.format(n))
else:
    print('{0} is not a leap year'.format(n))
