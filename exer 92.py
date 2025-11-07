from exer91 import OrdinalDate
def gregorian_date(day, year):
    days_jan = 31
    date = ''
    if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
       days_feb = 29+days_jan
       total_days = 366
    else:
       days_feb = 28+days_jan
       total_days = 365
    days_march = 31+days_feb
    days_april = 30+days_march
    days_may = 31+days_april
    days_june = 30+days_may
    days_july = 31+days_june
    days_august = 31+days_july
    days_sept = 30+days_august
    days_oct = 31+days_sept
    days_nov = 30+days_oct
    days_dec = 31+days_nov
    month = 0
    if day<=days_jan:
        month = 1
        if day<days_jan:
            date = day
        elif day == days_jan:
            date = days_jan
    elif day<=days_feb:
        month = 2
        if day<days_feb:
            date = day-days_jan
        elif day == days_feb:
            date = days_feb - days_jan
    elif day<=days_march:
        month = 3
        if day<days_march:
            date = day-days_feb
        elif day == days_march:
            date = days_march - days_feb
    elif day<=days_april:
        month = 4
        if day<days_april:
            date = day-days_march
        elif day == days_april:
            date = days_april - days_march
    elif day<=days_may:
        month = 5
        if day<days_may:
            date = day-days_april
        elif day == days_may:
            date = days_may - days_april
    elif day<=days_june:
        month = 6
        if day<days_june:
            date = day-days_may
        elif day == days_june:
            date = days_june - days_may
    elif day<=days_july:
        month = 7
        if day<days_july:
            date = day-days_june
        elif day == days_july:
            date = days_july - days_june
    elif day<=days_august:
        month = 8
        if day<days_august:
            date = day-days_july
        elif day == days_august:
            date = days_august - days_july
    elif day<=days_sept:
        month = 9
        if day<days_sept:
            date = day-days_august
        elif day == days_sept:
            date = days_sept - days_august
    elif day<=days_oct:
        month = 10
        if day<days_oct:
            date = day-days_sept
        elif day == days_oct:
            date = days_oct - days_sept
    elif day<=days_nov:
        month = 11
        if day<days_nov:
            date = day-days_oct
        elif day == days_nov:
            date = days_nov - days_oct
    elif day <= days_dec:
        month = 12
        if day < days_dec:
            date = day - days_nov
        elif day == days_dec:
            date = days_dec - days_nov
    if day>total_days:
        print(total_days)
        print('Invalid days entered.')
        exit()
    date = f'{date:02d}-{month:02d}-{year}'
    return date
def main():
    day = int(input('Please enter the day of the year: '))
    year = int(input('Please enter the year: '))
    output = gregorian_date(day, year)
    print(f'The {day} of {year} is {output}.')


a = int(input('Please enter the day: '))
b = int(input('Please enter the month: '))
c = int(input('Please enter the year: '))
ordinal = OrdinalDate(a,b,c)
gestation_period = 280
day = ordinal+280
year = c
if (c % 4 == 0 and c % 100 != 0) or (c % 400 == 0):
    total_days = 366
else:
    total_days = 365
if day>total_days:
    year = c+1
    day = day-total_days
    print()
output = gregorian_date(day,year)
print(f'The product will expire on {output}.')
