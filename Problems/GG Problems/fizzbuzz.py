# You are given a number  and you have to print your answer according to the following:
# If the number is divisible by 3, you print "Fizz" (without quotes)
# If the number is divisible by 5, you print "Buzz" (without quotes)
# If the number is divisible by both 3 and 5, you print "FizzBuzz" (without quotes)
# In any other case, you print the number itself

x= int(input("Enter your number: "))
f= "Fizz"
b= "Buzz"

if x%3==0 and x%5==0 :
    print(f+b)
elif x%3==0 :
        print(f)
elif x%5==0 :
        print(b)
else : 
        print(x)
