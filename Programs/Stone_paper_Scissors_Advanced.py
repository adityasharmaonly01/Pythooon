import random
print("Lets play stone, paper, scissors")
print('''  Stone- 1
  Paper- 2
Scissors-3''')
print()
l= ["Stone","Paper","Scissors"]
score= 0
computer_score = 0
invalid_choice= "You Entered a invalid choice"
def play_game() :
    try:  
        n = int(input("Enter your Choice: "))
        if n==1 or n==2 or n==3 or n!="":
            game_choice = random.choice(l) 
            user_choice= l[n-1]
            win = "Congrats ! You Win"
            lose = "OOPS ! You Lose"
            global score
            global computer_score
            if game_choice==user_choice:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\nThis round is a draw")
            elif game_choice==l[0] and user_choice==l[1]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
                score+=1
            elif game_choice==l[1] and user_choice==l[0]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
                computer_score+=1
            elif game_choice==l[1] and user_choice==l[2]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
                score+=1
            elif game_choice==l[2] and user_choice==l[0]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",win)
                score+=1
            elif game_choice==l[0] and user_choice==l[2]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
                computer_score+=1
            elif game_choice==l[2] and user_choice==l[1]:
                print("Computer pick:",game_choice,"\nYou pick     :",user_choice,"\n",lose)
                computer_score+=1
            print("")
            try:
                restart = int(input("Enter number \"1\" for next round \nenter number \"2\" to see final score: "))
            except ValueError:
                print(invalid_choice)
            if restart==1 or restart ==2 or restart!="":
                if restart == 1:
                    play_game()
                elif restart==2:
                    print("Your score is:", score)
                    print("Computer score is:", computer_score)
                    if computer_score==score:
                        print("The final result is Draw")  
                    elif computer_score<score:
                        print("The final result is Win")  
                    elif computer_score>score:
                        print("The final result is Lose") 
                    try:
                        restart2= input("Do you want to continue the game to improve your score ? \nEnter Yes or No: ")
                        if restart2.lower()== "yes" or restart2.lower()== "no" or restart != "" :
                            if restart2.lower()== "no":
                                print("Byieieieieieieie")
                            elif restart2.lower()== "yes":
                                play_game()
                        else:
                            print(invalid_choice)
                    except ValueError:
                        print(invalid_choice)
            else:
                 print(invalid_choice)
        else:
            print(invalid_choice)
    except ValueError:
        print(invalid_choice)
play_game()