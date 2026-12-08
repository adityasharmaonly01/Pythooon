from tkinter import *
a= Tk()
a.title("ese hii")
a.geometry("600x400")
b= Label(a, text="counter App preview")
b.pack()
d=0
c= Label(a, text=d)
c.pack()
def inc(): 
    global d
    d=d+1
    c.config(text=d)
def dec():
    global d
    d=d-1
    c.config(text=d)
def reset():  
    global d
    d=0
    c.config(text=d)
btn1= Button(a, text="increase", command=inc)
btn1.pack()
btn2= Button(a, text="decrease", command=dec)
btn2.pack()
btn3= Button(a, text="reset", command=reset)
btn3.pack()
a.mainloop()

    
