f=open("example52","a")
print(f)
content=f.read
print(content)
f.write("sharmi")
f.close()

f.open("Example52","r+")
print(f.read)
