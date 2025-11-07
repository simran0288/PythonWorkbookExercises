s1 = float(input('Please enter the length of first side of triangle. '))
s2 = float(input('Please enter the length of second side of triangle. '))
s3 = float(input('Please enter the length of third side of triangle.' ))
triangle = ''
if s1 == s2 and s2 == s3:
    triangle = 'equilateral'
elif (s1 == s2 and s2 != s3) or (s2==s3 and s3 != s1) or (s1==s3 and s1 != s2):
    triangle = 'isosceles'
else:
    triangle = 'scalene'
if triangle != '':
    print(f'The triangle is {triangle}.')