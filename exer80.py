number = int(input('Please enter an integer: '))
if number < 2:
    print('Invalid integer entered.')
else:
    print(f'The prime factors of {number} are:')
    factor = 2
    while factor <= number:
        if number % factor == 0:
            print(factor)
            number = number // factor
        else:
            factor += 1