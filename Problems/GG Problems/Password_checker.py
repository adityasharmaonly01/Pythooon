password = input("Enter your password here: ")
cond1 = []
cond2 = []
cond3 = []
num_of_condition_true = 0
numbers = "0123456789"
alphabets = "abcdefghijklmnopqrstuvwxyz"
for p in range(0,len(password)):
    if password[p] in numbers:
        cond1.append(password[p])
    elif password[p] in alphabets:
        cond2.append(password[p])
    elif password[p] in alphabets.upper():
        cond3.append(password[p])
else:
    for n in range(0,len(numbers)):
        if numbers[n] in cond1:
            num_of_condition_true+=1
            break
    for a in range(0,len(alphabets)):
        if alphabets[a] in cond2:
            num_of_condition_true+=1
            break
    for a in range(0,len(alphabets)):
        if alphabets[a].upper() in cond3:
            num_of_condition_true+=1
            break
if num_of_condition_true==3 and len(password) >=8 :
    print("Your password is strong")
elif num_of_condition_true==2 and len(password) >=6:
    print("Your password is not enough strong")
else:
    print("Your password is weak")