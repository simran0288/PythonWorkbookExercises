length1 = float(input('Please enter the length of first side of the triangle: '))
length2 = float(input('Please enter the length of second side of the triangle: '))
length3 = float(input('Please enter the length of third side of the triangle: '))
s = (length1+length2+length3)/2
area = (s*(s-length1)*(s-length2)*(s-length3))**(1/2)
print(f'The area of the triangle is {area}')