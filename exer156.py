number = input('Please enter a number(Press enter to exit): ')
addition = 0
while number != '':
    try:
        number=float(number)
        addition += number
        print(f'The sum of number(s) entered is {addition}.')
    except ValueError:
        print(f'Please enter a number.')
    number = input('Please enter a number(Press enter to exit): ')
print(f'The final sum is {addition}.')