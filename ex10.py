a=[[7,7,8],[9,7,6]]
b=[[2,1,3],[4,6,7]]
c=[[0,0,0],[0,0,0]]
for i in range(len(a)):
    for j in range(len(a[0])):
        c[i][j]=a[i][j]+b[i][j]
print("\nActual matrix a")
for i in a:
    print(i)
print("\nActual matrix")
for i in b:
    print(i)
print("\nAddition")
for i in c:
    print(i)