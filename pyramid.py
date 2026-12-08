n = int(input("Enter the number of floors you want: "))
star = "*"
num_star= -1
num_space=n-1
for r in range(1,n+1):
    num_star+=2
    print((" "*num_space)+(star*num_star))
    num_space-=1

