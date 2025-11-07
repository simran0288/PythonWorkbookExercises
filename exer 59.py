year = int(input('Please enter the year: '))
month = int(input('Please enter the month: '))
day = int(input('Please enter day: '))
date = f'{year:02d}-{month:02d}-{day:02d}'
if month in [1,3,5,7,8,10,12]:
    if 0<day<=30 :
        day = day+1
    elif day == 31:
        if month!=12:
            month = month+1
            day = 1
        elif month == 12:
            year = year+1
            month = 1
            day = 1
elif month in [4,6,9,11]:
    if 0 < day <= 29:
        day = day + 1
    elif day == 30:
        month = month+1
        day = 1
elif month == 2:
    if 0<day<=27:
        day = day+1
    elif (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        if day == 28:
            day = day+1
        elif day == 29:
            month = month+1
            day = 1
    else:
        if day == 28:
            month = month+1
            day = 1
next_day = f'{year:02d}-{month:02d}-{day:02d}'
if date!=next_day:
    print(f'The day immediately after {date} is {next_day}')
else:
    print('Please enter valid date.')