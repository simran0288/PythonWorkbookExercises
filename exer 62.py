
green = [0, 37]
red = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30,32, 34,36]
black = [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
from random import randrange
number = randrange(0,38)
print(f'The spin result is {number}...')
if number == 37:
    print(f'Pay 00')
else:
    print(f'Pay {number}')
if number in black:
    print('Pay Black')
elif number in red:
    print('Pay Red')
if number%2 == 0 and number!=0:
    print('Pay Even')
elif number%2!=0  and number!=37:
    print('Pay Odd')
if 1<=number<=18:
    print('Pay 1 to 18')
elif 19<=number<=36:
    print('Pay 19 to 36')

