# Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.
s = input("Write your sentence here: ")
sentence = s.lower()
a= "a"
e= "e"
i= "i"
o= "o"
u= "u"
number_of_vowels = 0
n=0
length = len(sentence)
for r in range(0,length)  :
    if a in sentence[r] or e in sentence[r] or i in sentence[r] or o in sentence[r] or u in sentence[r] :
        number_of_vowels+=1
else:
    print("There are", number_of_vowels, "vowels in the given sentence")