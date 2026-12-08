a= float(input("Enter the coeficient of \"x^2\" :  "))
b= float(input("Enter the coeficient of \"x\" :  "))
c= float(input("Enter the value of constant term :  "))
 

if (b**2)-4*a*c > 0:
   R1= (-b+ (((b**2)-4*a*c)**(1/2)))/(2*a)
   R2= (-b- (((b**2)-4*a*c)**(1/2)))/(2*a)
   print("The Roots are real and distinct :-")
   print("x =", R1,",",R2)
elif (b**2)-4*a*c == 0 :
    Z= (-b)/(2*a)
    print("The roots are real and equal :-")
    print("x=",Z)
elif (b**2)-4*a*c<0 :
    print("The roots are imaginary and can't be solved")

