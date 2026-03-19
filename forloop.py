a=[]
sum=0
b=int(input("Enter the number you want to add:"))
for i in range(b):
    n=int(input("Enter number"+(str(i+1))))
    a.append(n)
for i in a:
    sum=sum+i
print(sum)
avg=sum//10
print(avg)
