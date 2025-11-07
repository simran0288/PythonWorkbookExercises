#In this exercise you will create a program that computes the average of a collection of
# values entered by the user. The user will enter 0 as a sentinel value to indicate that
# no further values will be provided. Your program should display an appropriate
#error message if the first value entered by the user is 0

number = int(input('Please enter the first number: '))
if number == 0:
    print('The entered value was not valid.')
else:
 total_numbers_entered = 1
 total = number
 while number!=0:
  number = int(input('Please enter next number: '))
  if number!=0:
    total += number
    total_numbers_entered += 1
    average = total/total_numbers_entered
    print(f'The average of all non-zero numbers entered is {average:.2f}.')


