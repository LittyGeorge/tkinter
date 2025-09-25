from tkinter import *


window=Tk()

window.title("CALCULATOR")



window.geometry("350x520")
window.minsize(300,400)
window.maxsize(800,800)



box1=Entry(width=55)
box1.grid(row=1,column=1,columnspan=4)
text=0
box1.insert(len(box1.get()),text)




def clear():

    box1.delete(0,END)
    text=0
    box1.insert(len(box1.get()),text)

   
def one():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="1"
    box1.insert(0,text)


def two():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="2"
    box1.insert(len(box1.get()),text)
   
def three():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="3"
    box1.insert(len(box1.get()),text)

def four():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="4"
    box1.insert(len(box1.get()),text)

def five():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="5"
    box1.insert(len(box1.get()),text)

def six():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="6"
    box1.insert(len(box1.get()),text)

def seven():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="7"
    box1.insert(len(box1.get()),text)

def eight():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="8"
    box1.insert(len(box1.get()),text)


def nine():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="9"
    box1.insert(len(box1.get()),text)

def zero():
    text="0"
    box1.insert(len(box1.get()),text)
    

def dot():
    a=box1.get()
    if a.startswith("0"):
        box1.delete(0,END)
    text="."
    box1.insert(len(box1.get()),text)

def clea():
    box1.delete(len(box1.get())-1,END)
    if len(box1.get())==0:
        box1.insert(0,0)
   

def add():

    a=box1.get()
    if a[-1] in  ["-","+","/","*","%"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"+")
    else:
        box1.insert(len(box1.get()),"+")
    
    


def sub():
    
    a=box1.get()
    if a[-1] in  ["-","+","/","*"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"-")
    else:
        box1.insert(len(box1.get()),"-")
    
def mul():
   
    a=box1.get()
    if a[-1] in  ["-","+","/","*"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"*")
    
    else:
        box1.insert(len(box1.get()),"*")
    
def div():
   
    a=box1.get()
    if a[-1] in  ["-","+","/","*"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"/")
    else:
        box1.insert(len(box1.get()),"/")
def mod():
   
    a=box1.get()
    if a[-1] in  ["-","+","/","*","**"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"%")
    else:
        box1.insert(len(box1.get()),"%")


def sqrt():
    a=box1.get()
    if a[-1] in  ["-","+","/","*","**"]:
        box1.delete(len(box1.get())-1,END)
        box1.insert(len(box1.get()),"**")
    else:
        box1.insert(len(box1.get()),"**")

def equal():
    res=eval(box1.get())
    box1.delete(0,END)
    box1.insert(0,res)



button=Button(text="%",width=9,height=4,bg="grey",command=mod)
button.grid(row=5,column=1)
button=Button(text="CE",width=9,height=4,bg="grey",command=clea)
button.grid(row=5,column=2)
button=Button(text="C",width=9,height=4,command=clear,bg="grey")
button.grid(row=5,column=3)
button=Button(text="/",width=9,height=4,bg="grey",command=div)
button.grid(row=5,column=4)


button=Button(text="7",width=9,height=4,command=seven)
button.grid(row=6,column=1)
button=Button(text="8",width=9,height=4,command=eight)
button.grid(row=6,column=2)
button=Button(text="9",width=9,height=4,command=nine)
button.grid(row=6,column=3)
button=Button(text="+",width=9,height=4,bg="grey",command=add)
button.grid(row=6,column=4)



button=Button(text="4",width=9,height=4,command=four)
button.grid(row=7,column=1)
button=Button(text="5",width=9,height=4,command=five)
button.grid(row=7,column=2)
button=Button(text="6",width=9,height=4,command=six)
button.grid(row=7,column=3)
button=Button(text="*",width=9,height=4,bg="grey",command=mul)
button.grid(row=7,column=4)



button=Button(text="-",width=9,height=5,bg="grey",command=sub)
button.grid(row=8,column=4)
button=Button(text="1",width=9,height=5,command=one)
button.grid(row=8,column=1)
button=Button(text="2",width=9,height=5,command=two)
button.grid(row=8,column=2)
button=Button(text="3",width=9,height=5,command=three)
button.grid(row=8,column=3)



button=Button(text=".",width=9,height=5,bg="grey",command=dot)
button.grid(row=9,column=1)
button=Button(text="0",width=9,height=5,command=zero)
button.grid(row=9,column=2)
button=Button(text="**",width=9,height=5,bg="grey",command=sqrt)
button.grid(row=9,column=3)
button=Button(text="=",width=9,height=5,bg="red",command=equal)
button.grid(row=9,column=4)




window.mainloop()