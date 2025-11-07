def OrdinalDate(a,b,c):
    day = 0
    if b == 1:
        day = a
    elif b>1:
        day = 31
    if b > 2:
        if (c%4 == 0 and c%100 != 0) or (c%400 == 0):
         day +=  29
        else:
         day += 28
    elif b == 2:
        day += a
    if b == 3:
        day += a
    elif b>3:
        day += 31
    if b == 4:
        day += a
    elif b > 4:
        day += 30
    if b == 5:
        day += a
    elif b > 5:
        day += 31
    if b == 6:
        day += a
    elif b > 6:
        day += 30
    if b == 7:
        day += a
    elif b > 7:
        day += 31
    if b == 8:
        day += a
    elif b > 8:
        day += 31
    if b == 9:
        day += a
    elif b > 9:
        day += 30
    if b == 10:
        day += a
    elif b > 10:
        day += 31
    if b == 11:
        day += a
    elif b > 11:
        day += 30
    if b == 12:
        day += a
    elif b > 12:
        day += 31
    return day
def main():
    a = int(input('Please enter the day: '))
    b = int(input('Please enter the month: '))
    c = int(input('Please enter the year: '))
    day_of_the_year = OrdinalDate(a,b,c)
    print(f'{a}-{b:02d}-{c} is the {day_of_the_year} day of the year.')
if __name__ == '__main__':
 main()