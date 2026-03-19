from tkinter import *
root=Tk()
c=Canvas(root,width=400,height=300)
c.pack()
c.create_oval(100,100,300,300,width=5,fill="yellow")
c.create_arc(100,100,300,300,start=0,extent=-90,fill="red")
mainloop()
