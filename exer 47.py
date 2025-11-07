month = input('Please enter the month: ')
day = int(input('Please enter the any day of the entered month: '))
#Spring March 20
#Summer June 21
##Fall September 22
#Winter December 21
Winter = ['January','February']
Spring = ['April', 'May']
Fall = ['October', 'November']
Summer = ['July','August']
season = ''
if day <= 0 or day > 31:
    print('Please enter valid day.')
if month in Winter:
    season = 'Winter'
elif month in Spring:
    season = 'Spring'
elif month in Summer:
    season = 'Summer'
elif month in Fall:
    season = 'Fall'
elif month == 'March':
    if day < 20:
        season = 'Winter'
    else:
        season = 'Spring'
elif month == 'June':
    if day < 21:
        season = 'Spring'
    else:
        season = 'Summer'
elif month == 'September':
    if day < 22:
        season = 'Summer'
    else:
        season = 'Fall'
elif month == 'December':
    if day < 21:
        season = 'Fall'
    else:
        season = 'Winter'
else:
    print('Please enter valid month')
if season != '':
 print(f'The season associated with {month} {day} is {season}.')
