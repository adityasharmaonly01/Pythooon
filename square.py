l= int(input("Enter the length of the square: "))

if l==1:
    print("*")
elif l<0:
    print("length can't be negative")
else:
    print("* "*l)
    for r in range(1,l-1):  
        print(("*"+(" "*((2*(l-1))-1))+"*"))
    else:
        print("* "*l)
