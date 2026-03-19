def primeNumber(a):
    count=0
    for i in range(2,a):
        if a%i==0:
            count=count+1
            break
    return count
def primeNumberBetweenRange(a,b):
    for i in range(a,b+1):
        res=primeNumber(i)
        if res==0:
            print(i,"\t")
a=int(input("Enter a number:"))
b=int(input("Enter a another number:"))
primeNumberBetweenRange(a,b)
