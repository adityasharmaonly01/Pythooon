n= int(input("Enter a number: "))

bin = []
while n!=0 :
    if n%2==0:
        bin.append(0)
        n = n//2
    elif n%2!=0:
        bin.append(1)
        n = n//2
num = ""
for a in range(1,len(bin)+1):
    num = num+(str(bin[-a]))
print(num)





