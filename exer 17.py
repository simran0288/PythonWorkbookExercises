#mass of water from user
import math
m = float(input("Please enter the mass of water in grams: "))
#temp change from user
t = float(input("Please enter the temperature change in degrees Celcius: "))
q = (m*4.186*t)
print(q)