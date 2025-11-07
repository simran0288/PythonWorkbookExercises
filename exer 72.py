number = ''
for i in range(1,101):
    if i%3==0 and i%5==0:
        number = 'Fizz-Buzz'
    elif i%3 ==0:
        number = 'Fizz'
    elif i%5 == 0:
        number = 'Buzz'
    else:
        number = i
    print(f'{i:<3}  {number:<9}')
