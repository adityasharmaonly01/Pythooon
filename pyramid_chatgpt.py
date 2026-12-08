n = int(input("Enter the number of floorsr you want: "))
for r in range(1, n+1):
    print(" "* (n-r), "*"*(2*r-1))