days = int(input('Please enter the number of days: '))
hours = int(input('Please enter the number of hours: '))
minutes = int(input('Please enter the number of minutes: '))
seconds = int(input('Please enter the number of seconds: '))
day_seconds = days*24*60*60
hour_seconds = hours*60*60
minutes_seconds = minutes*60
seconds = day_seconds+hour_seconds+minutes_seconds+seconds
print(f'Total number of seconds represented by this duration are {seconds}')
