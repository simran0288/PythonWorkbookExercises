def imperial_volume(number_of_units,unit_of_measurement):
    teaspoon = 0
    tablespoon = 0
    cups = 0
    teaspoon_in_tablespoon = 3
    tablespoon_in_cup = 16
    teaspoon_in_cup = 48
    if unit_of_measurement == 'cup':
        cups = number_of_units
    elif unit_of_measurement == 'tablespoon':
        if number_of_units>=tablespoon_in_cup:
            cups = number_of_units//tablespoon_in_cup
            tablespoon = number_of_units-(tablespoon_in_cup*cups)
        else:
            tablespoon = number_of_units
    elif unit_of_measurement == 'teaspoon':
        if number_of_units>=teaspoon_in_cup:
            cups = number_of_units//teaspoon_in_cup
            teaspoon_left = number_of_units-(teaspoon_in_cup*cups)
            if teaspoon_left>=teaspoon_in_tablespoon:
                tablespoon = teaspoon_left//teaspoon_in_tablespoon
                teaspoon_left = teaspoon_left-(tablespoon*teaspoon_in_tablespoon)
                teaspoon = teaspoon_left
            else:
                teaspoon = teaspoon_left
        elif number_of_units >= teaspoon_in_tablespoon:
            tablespoon = number_of_units // teaspoon_in_tablespoon
            teaspoon_left = number_of_units - (tablespoon * teaspoon_in_tablespoon)
            teaspoon = teaspoon_left
        else:
            teaspoon = number_of_units
    return f'{cups} cups, {tablespoon} tablespoons, {teaspoon} teaspoons'
units = 48
unit = 'teaspoon'
output = imperial_volume(units,unit)
print(output)