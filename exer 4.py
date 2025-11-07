width = float(input('Please enter the width of room in feet: '))
length = float(input('Please enter the length of room in feet: '))
area = length*width
area_in_acre = area/43560
print(f'The area of the field is {area_in_acre} acres.')