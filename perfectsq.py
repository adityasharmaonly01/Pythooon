n = int(input("Enter a number: "))
b= "no"
for a in range(1,n):
    if a**(2) == n:
        b= "yes"
        a= n
print(b)