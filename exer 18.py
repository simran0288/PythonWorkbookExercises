import math
height = float(input('Please enter the height of the cylinder.'))
radius = float(input('Please enter the radius of the cylinder.'))
volume = (math.pi*(radius**2))*height
print("The volume of the cylinder is %.1f" %volume)