##Write a program that determines the name of a shape from its number of sides.
# Read the number of sides from the user and then report the appropriate name as part of a
# meaningful message. Your program should support shapes with anywhere from 3 up to
# (and including) 10 sides. If a number of sides outside of this range is entered
#then your program should display an appropriate error message.
sides = int(input('Please enter the number of sides of the shape.'))
if sides < 3 or sides > 10:
    print('This program only supports the shapes with sides in range 3 to 10.')
else:
 if sides == 3:
    shape = 'Triangle'
 elif sides == 4:
    shape = 'Quadrilateral'
 elif sides == 5:
    shape = 'Pentagon'
 elif sides == 6:
    shape = 'Hexagon'
 elif sides == 7:
    shape = 'Heptagon'
 elif sides == 8:
    shape = 'Octagon'
 elif sides == 9:
    shape = 'Nonagon'
 elif sides == 10:
    shape = 'Decagon'
 print(f'The name of the shape with {sides} sides is {shape}.')



