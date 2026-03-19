def fun(n1,n2,n3):   
    if(n1>n2) and (n1>n3):
        print(n1,"is greatest")
    if(n2>n1) and (n2>n3):
        print(n2,"is greatest")
    else:
        print(n3,"is greatest")
a=int(input("Enter first number"))
b=int(input("Enter second number"))
c=int(input("enter third number"))
fun(a,b,c)
