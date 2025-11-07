month = input('Please enter the month: ')
day = int(input('Please enter the day: '))
if month == 'January':
    if day == 1:
        print(f'{month} {day} is New Year\'s Day.')
elif month == 'July':
    if day == 1:
        print(f'{month} {day} is Canada Day.')
elif month == 'December':
    if day == 25:
        print(f'{month} {day} is Christmas Day.')
else:
    print(f'{month} {day} does not correspond to a fixed-date holiday.')