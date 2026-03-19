def powerCal(a,b):
    sum=a
    for i in range(1,b):
        sum=sum*a
    return sum
def count(n):
    count=0
    while(n!=0):
        count+=1
        n=n//10
    return count
def ArmstrongNumber(n):
    c=count(n)
    sum=0
    while(n!=0):
        y=n%10;
        digit=powerCal(y,c)
        sum=sum+digit
        n=n//10
    return sum
n=int(input())
res=ArmstrongNumber(n)
if(res==n):
    print(n,"Armstrong number")
else:
    print(n,"not a armstrong number")
