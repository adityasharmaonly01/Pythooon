r1=["1","2","3"]
r2=["4","5","6"]
r3=["7","8","9"]
p1="x"
p2="o"
def table():
    print(r1)
    print(r2)
    print(r3)
table()
def newtbl(a,p):
    if a in r1:
        r1[(int(a))-1]=p
    elif a in r2:
        r2[(int(a))-4]=p
    elif a in r3:
        r3[(int(a))-7]=p
    elif a not in r1 or a not in r2 or a not in r3:
        print("enter a valid position")
end=1




def check():
    global end
    if r1[0]==r1[1] and r1[1]==r1[2]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        return
    elif r1[0]==r2[0] and r2[0]==r3[0]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r1[1]==r2[1] and r2[1]==r3[1]:
        end=0
        if r1[1]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r1[2]==r2[2] and r2[2]==r3[2]:
        end=0
        if r1[2]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r1[0]==r2[1] and r2[1]==r3[2]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r1[2]==r2[1] and r2[1]==r3[0]:
        end=0
        if r1[2]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r2[0]==r2[1] and r2[1]==r2[2]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r2[0]==r2[1] and r2[1]==r2[2]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
    elif r3[0]==r3[1] and r3[1]==r3[2]:
        end=0
        if r1[0]=="x":
            print("x win")
        else:
            print("o wins")
        
        return
while end!=0:
    x=input("player X enter pos: ")

    newtbl(x,p1)
    table()
    check()
    if end==0:
        break
    o=input("player O enter pos: ")
    newtbl(o,p2)
    table()
    check()