from tkinter import *
import tkinter.messagebox as messagebox
root=Tk()
root.geometry("400x400")
def getvalue():
    ans=entry.get()
    messagebox.showinfo("Hello",ans)
lb1=Label(root,text="Enter your name:")
entry=Entry(root)
btn=Button(root,text="Click Me",command=getvalue)
lb1.pack(side=LEFT,padx=10,pady=10)
entry.pack(side=LEFT)
btn.pack(side=BOTTOM,pady=140)
mainloop()
