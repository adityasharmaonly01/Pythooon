n= input("Enter a number: ")
i = (float(n))//1
bin = []
while i!=0 :
    if i%2==0:
        bin.append(0)
        i = i//2
    elif i%2!=0:
        bin.append(1)
        i = i//2
num = ""
for a in range(1,len(bin)+1):
    num = num+(str(bin[-a]))
print(num)
for b in range(0,len(n)):
    if n[b]==".":
        dot = b
dec = "0."
for c in range(dot+1, len(n)):
    dec= dec+ (str(n[c]))







