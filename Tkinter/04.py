import random
numbers = []
for i in range(1,101):
    numbers.append(i)
computer_number = random.choice(numbers)
from tkinter import *
wandow = Tk()
wandow.title("Number Guessing Game")
wandow.geometry("1300x600")
head = Label(wandow, text="THE NUMBER GUESSING GAME",font=("Verdana",20), fg="blue")
head.pack()
note = Label(wandow, text="Guess a NUMBER between \"1\" to \"100\"\nYou have ten attempts to guess it",font=("Verdana",15), fg="blue")
note.pack()
T1 = Label(wandow,text="GUESS A NUMBER", font= ("bold"), fg = "red")
T1.pack()
user_number = Entry(wandow, font=(30))
user_number.pack()
# h = Label(text=computer_number)
# h.pack()
wandow.mainloop()