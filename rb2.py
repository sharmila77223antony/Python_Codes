from tkinter import *
import tkinter.messagebox as messagebox
root=Tk()
v=IntVar()
v.set(1)
root.geometry("400x400")
def getvalue():
    ans=v.get()
    if ans==1:
        messagebox.showinfo("You pressed C")
    elif ans==2:
        messagebox.showinfo("You pressed C++")
    elif ans==3:
        messagebox.showinfo("You pressed Java")
    elif ans==4:
        messagebox.showinfo("You pressed Python")
    elif ans==5:
        messagebox.showinfo("You pressed PHP")
    else:
        pass
values={(1,"C"),(2,"C++"),(3,"Java"),(4,"Python"),(5,"PHP")}
Label(root,text="Choose your fav program").pack()
for val,program in values:
    Radiobutton(root,text=program,value=val,variable=v,command=getvalue).pack()
mainloop()

        

    
         
