x = input('Please enter x coordinate (Enter to quit): ')
x_list = []
y_list = []
sum_x = 0
sum_y = 0
sum_xy = 0
sum_x_squared = 0
values_entered = 0
while x != '':
 x = float(x)
 y = float(input('Please enter y coordinate: '))
 x_list.append(x)
 y_list.append(y)
 values_entered += 1
 sum_x += x
 sum_y += y
 sum_xy += x*y
 sum_x_squared+=  x*x
 x = input('Please enter x coordinate (Enter to quit): ')

average_x = sum_x/values_entered
average_y = sum_y/values_entered
m = (sum_xy-((sum_x*sum_y)/values_entered))/(sum_x_squared-((sum_x**2)/values_entered))
b = average_y-(m*average_x)
print(f'Formula for line of best fit is: y = {m:.2f}x + {b:.2f}')


