s = input("Enter your sentence: ")
letter_counter = 0
position = 0
for i in range(0,len(s)):
    if s[position]!= " " or s[position]!= "" :
        letter_counter +=1
    position+=1
print(letter_counter)


    