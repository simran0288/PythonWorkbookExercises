#ask user to input 3 values a,b and c
a = float(input("Please enter any number a:"))
b = float(input("Please enter any number b:"))
c = float(input("Please enter any number c:"))
#compute the solution for ax^2+bx+c = 0 using the inputs from the user
import math
from math import sqrt
sq = (b**2-4*a*c)
if sq >=0 and a!= 0:
   x1 = (-b+sqrt(sq))/(2*a)
   x2 = (-b-sqrt(sq))/(2*a)
   if x1 != x2:
    print("The two possible value of x are", x1,"and", x2)
   else:
    print(f'The only root of the equation is {x1}.')
else:
   print("Invalid")

