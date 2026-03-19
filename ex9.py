from array import *
cc=0
a=array('i',[2,2,4,5,6,7,8,7,7,9,2,4,5,5,8,8,7,7])
fnum=int(input("Enter a number to find:"))
for i in a:
    if i==fnum:
        cc=cc+1
print("actual elements of a",a)
print("\nThe number {} is occur {} times".format(fnum,cc))
print("\nThe number {} occur {} times".format(fnum,a.count(fnum)))