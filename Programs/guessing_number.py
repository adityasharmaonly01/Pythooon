import random
num= []
print('''guess number between 1 to 100
You have 10 guesses''')
l=10
for e in range(1,101):
    num.append(e)
n=random.choice(num)
while l!=0:
    a=int(input("Guess: "))
    if a==n:
        print("you guessed right no. is",a)
        break
    elif a>n:
        l=l-1
        print(l," Guesses left")
        print("lower")
    elif a<n:
        l=l-1
        print("higher")
        print(l," Guesses left")
    if l==0:
        print("you loose, number was",n)
