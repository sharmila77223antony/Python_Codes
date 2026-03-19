
s_uname="Sharmi"
s_pwd="77"
name=input("Enter your name:")
pwd=input("Enter a password:")
def validate():
    if (s_uname==name and s_pwd==pwd):
        return True
    else:
        return False
a=validate()
print(a)
