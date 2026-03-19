def primeNumber(n):
    count=0
    for i in range(2,n):
        if n%i==0:
            count=count+1
    return count
n=int(input("Enter a number:"))
res=primeNumber(n)
if res==0:
    print("Prime Number")
else:
    print("Not a prime number")
