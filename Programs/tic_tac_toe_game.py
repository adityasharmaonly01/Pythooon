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
end=1
def whowin(r,k):
    global end
    end=0
    if r[k]=="x":
        print("x win")
    else:
        print("o wins")
    return
def check():
    if r1[0]==r1[1] and r1[1]==r1[2]:
        whowin(r1,0)
        return
    elif r1[0]==r2[0] and r2[0]==r3[0]:
        whowin(r1,0)
        return
    elif r1[1]==r2[1] and r2[1]==r3[1]:
        whowin(r1,1)
        return
    elif r1[2]==r2[2] and r2[2]==r3[2]:
        whowin(r1,2)
        return
    elif r1[0]==r2[1] and r2[1]==r3[2]:
        whowin(r1,0)
        return
    elif r1[2]==r2[1] and r2[1]==r3[0]:
        whowin(r1,2)
        return
    elif r2[0]==r2[1] and r2[1]==r2[2]:
        whowin(r2,0)
        return
    elif r3[0]==r3[1] and r3[1]==r3[2]:
        whowin(r3,0)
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