import random

number = random.randint(1, 101)
print(number)

maximum = number
max_value_updated_times = 0

for i in range(1, 100):
    new_number = random.randint(1, 100)
    print(new_number, end=' ')

    if new_number > number:
        maximum = new_number
        number = new_number
        max_value_updated_times += 1

print(f'\nThe maximum value found was {maximum}.')
print(f'The max value was updated {max_value_updated_times} times.')