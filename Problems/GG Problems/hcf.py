a=int(input(": "))
b=int(input(": "))
hcf=1
for i in range(a,0,-1):
    if a%i==0 and b%i==0:
        hcf=i
        break
print(hcf)
