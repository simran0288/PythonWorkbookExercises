total = 0
age = input('Please enter the age of first guest: ')
while age != '':
    age =  int(age)
    if 0<=age<=2:
        fee = 0.00
    elif 3<=age<=12:
        fee = 14.00
    elif age>= 65:
        fee = 18.00
    else:
        fee = 23.00
    total += fee
    age = input('Please enter the age of next guest (blank to quit): ')
print(f'The total admission cost for all guests is ${total:.2f}.')
