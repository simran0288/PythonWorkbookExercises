number = int(input('Please enter an integer: '))

while number > 0:
    add = 0
    print(number)

    while add != 1:
        if number % 2 == 0:
            add = number // 2
            print(add)
        else:
            add = (number * 3) + 1
            print(add)

        number = add

    number = int(input('Please enter an integer: '))
