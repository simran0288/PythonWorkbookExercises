import math

n = int(input('Please enter the number of sides of regular polygon: '))
s = float(input('Please enter the length of a side of a regular polygon: '))
area = (n*(s**2))/(4*math.tan(math.pi/n))
print(f'Area of the polygon is {area}.')