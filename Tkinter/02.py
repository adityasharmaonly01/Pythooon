from tkinter import *
a = Tk()
c= Entry(a)
c.pack()
b = Label(a, text="YAHA LIKHO")
b.pack()
def dikhao():
    b.config(text=c.get())
button = Button(a,text="DEKHO", command=dikhao).pack()
a.mainloop()