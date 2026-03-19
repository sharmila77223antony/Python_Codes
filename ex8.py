n=("BbCcDdFfGgHhJjKkLlMmNnPpQqRrSsTtWwXxYyZzVv","AaEeIiOoUu","0123456789")
ccount=0
vcount=0
dcount=0
ocount=0
s=input("Enter a string:")
for i in s:
    if i in n[0]:
        ccount=ccount+1
    elif i in n[1]:
        vcount=vcount+1
    elif i in n[2]:
        dcount=dcount+1
    else:
        ocount=ocount+1
print("no of consonants={},vowels={},digits={},others={}".format(ccount,vcount,dcount,ocount))
