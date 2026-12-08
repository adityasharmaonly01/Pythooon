while True: 
    m= int(input("Enter the time in minutes: "))
    h= m//60
    rm= m - (h*60)
    print(h,"hours and",rm,"minutes")
    continue