from tkinter import *
import tkinter.messagebox as messagebox
root=Tk()
root.geometry("400x400")
chk1=IntVar()
chk2=IntVar()
chk3=IntVar()
def check():
    if chk1.get()==1:
        messagebox.showinfo("hello","You pressed C")
    elif chk2.get()==1:
        messagebox.showinfo("hello","You pressed Java")
    elif chk3.get()==1:
        messagebox.showinfo("hello","You pressed Python")
    else:
        pass
chkbttn1=Checkbutton(root,text="C",variable=chk1,onvalue=1,offvalue=0,height=2,width=10)
chkbttn2=Checkbutton(root,text="Java",variable=chk2,onvalue=1,offvalue=0,height=2,width=10)
chkbttn3=Checkbutton(root,text="Python",variable=chk3,onvalue=1,offvalue=0,height=2,width=10)
btn=Button(root,text="Click",command=check,width=10)
chkbttn1.pack()
chkbttn2.pack()
chkbttn3.pack()
btn.pack()
root.mainloop
        
