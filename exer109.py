from exer106 import number_of_days_in_month
def magic_date(day,month,year):
    year = str(year)
    magic_day = False
    number = month*day
    if len(str(number))==2:
        two_digit = year[2]+year[3]
        if two_digit == str(number) or two_digit == f'{str(number):02s}':
            magic_day = True
    elif len(str(number))<2:
        number = f'{number:02d}'
        number = str(number)
        two_digit = year[2] + year[3]
        if two_digit == str(number) or two_digit == f'{str(number):02s}':
            magic_day = True
    return magic_day
def main():
    for i in range(1900,2000):
        year = i
        for j in range(1,13):
            month = j
            days = number_of_days_in_month(month,year)
            for k in range(1,days+1):
             days = k
             output = magic_date(days,month,year)
             if output:
                 print(f'{days:02d}-{month:02d}-{year}')
if __name__ == '__main__':
    main()

