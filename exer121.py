import random
list_of_numbers = []
while len(list_of_numbers)<6:
    number = random.randint(1,49)
    if number not in list_of_numbers:
        list_of_numbers.append(number)
list_of_numbers.sort()
print('Your numbers are: ',end = ' ')
for i in list_of_numbers:
 print(i, end = ' ')
