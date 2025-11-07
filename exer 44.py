denomination = int(input('Please enter the denomination of a banknote: '))
name = ''
if denomination == 1:
    name = 'George Washington'
elif denomination == 2:
    name = 'Thomas Jefferson'
elif denomination == 5:
    name = 'Abraham Lincoln'
elif denomination == 10:
    name = 'Alexander Hamilton'
elif denomination == 20:
    name = 'Andrew Jackson'
elif denomination == 50:
    name = 'Ulysses S. Grant'
elif denomination == 100:
    name = 'Benjamin Franklin'
if name == '':
    print('The entered denomination does not correspond to any banknote.')
else:
    print(f'The name that appears on the banknote with denomination {denomination} is {name}.')