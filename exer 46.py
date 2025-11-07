
position = input('Please enter the position: ')
letter = position[0]
number = position[1]
if letter in 'aceg':
    if number in '1357':
        print('The square is black.')
    else:
        print('The square is white.')
elif letter in 'bdfh':
    if number in '2468':
        print('The square is black.')
    else:
        print('The square is white.')