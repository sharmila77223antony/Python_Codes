from tkinter import *
root=Tk()
#root.geometry('1200x400')
c=Canvas(root,width='400',height='500')
c.pack()
c.create_line(0,0,400,500,width='5',dash=(3,3),fill='blue')
c.create_rectangle(126,300,200,400,width='5',fill='purple',outline='green')
root.mainloop()
