import math
from math import radians
from math import sin
from math import cos


#enter the latitude and longitude of 2 points on Earth in degrees
t1 = radians(float(input("Enter the lati of a point on Earth in degrees: ")))
g1 = radians(float(input("Enter the longi of a point on Earth in degrees: ")))
t2 = radians(float(input("Enter the lati of a another point on Earth in degrees: ")))
g2 = radians(float(input("Enter the longi of another point on Earth in degrees: ")))
distance = 6371.01*math.acos(sin(t1)*sin(t2)+cos(t1)*cos(t2)*cos(g1-g2))
print(distance, "Km")
print(t1, t2, g1, g2)