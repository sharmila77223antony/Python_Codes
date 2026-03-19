from tkinter import *
import tkinter.messagebox as messagebox
root=Tk()
root.geometry("400x400")
def getvalue():
    messagebox.showinfo("Hello","You are pressed C [program")
rb1=Radiobutton(root,text="C program",command=getvalue,value=1)
rb2=Radiobutton(root,text="Java program",value=2)
rb1.pack()
rb2.pack()
mainloop()
