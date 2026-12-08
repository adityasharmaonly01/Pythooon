n = int(input("Enter a number: "))
g="* "
for a in range(0,n-2):
    print(" "*(n-a-3),g*(a+1))
for b in range(n-3,0,-1):
    print(" "*(n-b-2),g*(b))