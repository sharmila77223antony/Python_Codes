def powerCal(a,b):
    sum=a
    for i in range(1,b,1):
        sum=sum*a
    return sum
def digitCount(n):
    count=0;
    while(n!=0):
        count=count+1
        n=n/10
    return count
def Armstrong(n):
    b=digitCount(n)
    print(b)
    digit=0
    while(n!=0):
        a=n%10
        x=powerCal(a,b)
        digit=digit+x
        n=n/10
    return digit
n=int(input("Enter a number:"))
res=Armstrong(n)
print(res)
if(res==n):
    print("Armstrong number")
else:
    print("Not a Armstrong number")
