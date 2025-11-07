from math import sqrt
x1 = float(input('Enter the first x-coordinate: '))
y1 = float(input('Enter the first y-coordinate: '))
x2 = input('Enter the next x-coordinate (blank to quit): ')
first_x = x1
first_y = y1
distance = 0
while x2 != '':
 y2 = float(input('Enter the next y-coordinate: '))
 distance += sqrt(((float(x2)-x1)**2)+((y2-y1)**2))
 x1 = float(x2)
 y1 = y2
 x2 = input('Enter the next x-coordinate (blank to quit): ')
distance_from_last_to_first = sqrt(((float(x1)-first_x)**2)+((y1-first_y)**2))
perimeter = distance+distance_from_last_to_first
print(f'The perimeter of the polygon is {perimeter}.')
