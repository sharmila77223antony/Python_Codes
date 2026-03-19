def factorialNumber(n):
    fact=1
    for i in range(2,n+1):
        fact=fact*i
    return fact
n=int(input("Enter a number:"))
res=factorialNumber(n)
print(res)
