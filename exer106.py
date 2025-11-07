def number_of_days_in_month(month,year):
    year = str(year)
    if len(year)!= 4:
        print('Invalid year entered.')
        exit()
    for i in year:
        if i not in ['0','1','2','3','4','5','6','7','8','9']:
            print(i)
            print('Invalid year entered.')
            exit()
    if month in [1,3,5,7,8,10,12]:
        return 31
    elif month in [4,6,9,11]:
        return 30
    elif month == 2:
        year = int(year)
        if year % 400 == 0:
            return 29
        else:
            if year % 100 == 0:
                return 28
            else:
                if year % 4 == 0:
                    return 29
                else:
                    return 28
def main():
    month = int(input('Please enter a month: '))
    year = input('Please enter a year: ')
    days = number_of_days_in_month(month,year)
    print(f'The number of days in the entered month in the year {year} are {days}.')
if __name__ == '__main__':
    main()
