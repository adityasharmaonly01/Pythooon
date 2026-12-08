import random
print("Lets play stone, paper, scissors")
print('''  Stone- 1
  Paper- 2
Scissors-3''')
print()
l= ["Stone","Paper","Scissors"]
try:
    n = int(input("Enter your number: "))
    if n==1 or n==2 or n==3:
        game_choice = random.choice(l) 
        if n==1:
            user_choice = l[0]
        elif n==2 :
            user_choice = l[1]
        elif n==3 :
            user_choice = l[2]
        win = "Congrats ! You Win"
        lose = "OOPS ! You Lose"
      
        if game_choice==user_choice:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\nThis game is a draw")
        elif game_choice==l[0] and user_choice==l[1]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
        elif game_choice==l[0] and user_choice==l[2]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
        elif game_choice==l[1] and user_choice==l[0]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
        elif game_choice==l[1] and user_choice==l[2]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
        elif game_choice==l[2] and user_choice==l[0]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
        elif game_choice==l[2] and user_choice==l[1]:
            print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
    else:
        print("You entered a invalid choice")
except ValueError:
    print("You entered a invalid choice")