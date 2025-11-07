def total_the_values():
    number = input('Please enter a number or press Enter to Quit: ')
    if number:
        try:
            number = float(number)
            return number + total_the_values()
        except ValueError:
            print('Please enter valid number.')
            return total_the_values()
    else:
        return 0
print(total_the_values())