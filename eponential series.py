n= int(input("e to the power:"))
v= 1
for a in range(1,100):
    factorial = 1
    for b in range(1,a+1):
        factorial = factorial*b
    v = v + ((n**(a))/factorial)
print((v))