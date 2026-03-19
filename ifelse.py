m1=int(input("Enter mark1:"))
m2=int(input("Enter mark2:"))
m3=int(input("Enter mark3:"))
m4=int(input("Enter mark4:"))
m5=int(input("Enter mark5:"))
avg=(m1+m2+m3+m4+m5)/5
if(avg<35):
    print("Additional class is required")
else:
    print("You are good to go")
