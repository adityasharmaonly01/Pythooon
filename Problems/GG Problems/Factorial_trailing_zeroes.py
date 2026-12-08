# Write a Python program to find the number of zeros at the end of a factorial of a given positive number
def factorial(n):
    if n==1 or n==0:
        return 1
    return n*(factorial(n-1))


n = int(input("Enter your number here: "))
ten_power = 0
while (factorial(n))%((10)**(ten_power)) == 0:
    ten_power+=1
else:
    print("Number of zeroes in the factorial of given number :", ten_power-1)
