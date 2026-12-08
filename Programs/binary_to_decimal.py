n=input("Enter a binary number: ")
B=[]
for i in range(0,len(n)):
    B.append(int(n[i]))
D=0
for a in range(0,len(B)):
    D = D + ((B[-(a+1)])*(2**(a)))
print(D)