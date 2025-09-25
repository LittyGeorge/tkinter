from tkinter import *


window=Tk()

window.title("CALCULATOR")

window.geometry("400x400")
window.minsize(200,200)
window.maxsize(800,800)

text1=Label(text="ENTER THE 1ST NUMBER")
text1.grid(row=1,column=1)


text2=Label(text="ENTER THE 2ND NUMBER")
text2.grid(row=2,column=1)



box1=Entry(fg="green")
box1.grid(row=1,column=2)



box2=Entry(fg="blue")
box2.grid(row=2,column=2)



label1=Label()
label1.grid(row=3,column=1)


def clear():
    box1.delete(0,END)
    box2.delete(0,END)


def add():
    a=box1.get()
    b=box2.get()
    
    label1.config(text=int(a)+int(b))


def sub():
    a=box1.get()
    b=box2.get()
    
    label1.config(text=int(a)-int(b))


def div():
    a=box1.get()
    b=box2.get()
    
    label1.config(text=int(a)//int(b))


def mul():
    a=box1.get()
    b=box2.get()
    
    label1.config(text=int(a)*int(b))


button=Button(text="sub",command=sub,height=3,width=3,bg="grey")
button.grid(row=1,column=6)


button=Button(text="mul",command=mul,height=3,width=3,bg="grey")
button.grid(row=2,column=6)

button=Button(text="add",command=add,height=3,width=3,bg="grey")
button.grid(row=3,column=6)

button=Button(text="div",command=div,height=3,width=3,bg="grey")
button.grid(row=4,column=6)

button=Button(text="clear",command=clear,height=3,width=3,bg="grey")
button.grid(row=5,column=6)


window.mainloop()