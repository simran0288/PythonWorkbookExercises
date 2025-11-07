numbers = input('Please enter a number: ')
list_of_numbers = []
total = 0
values_entered = 0
while numbers!='':
    float_numbers = float(numbers)
    list_of_numbers.append(float_numbers)
    total += float_numbers
    values_entered += 1
    numbers = input('Please enter a number: ')
average = total/values_entered
below_average_list = []
average_list = []
above_average_list = []
for i in list_of_numbers:
    if i < average:
        below_average_list.append(i)
    elif i == average:
        average_list.append(i)
    else:
        above_average_list.append(i)
print(f'List of values below average: {below_average_list}')
print(f'List of average values: {average_list}')
print(f'List of values above average: {above_average_list}')