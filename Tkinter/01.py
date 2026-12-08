from tkinter import *
a = Tk()
a.title("APP")
a.geometry("400x300")
def d():
    e = Label(a,text="HO GYA JI CLICK")
    e.pack()
b= Label(a, text="HELLO JI")
b.pack()
c = Button(a, text="CLICK KRO JI", command=d)
c.pack()
a.mainloop()
