negative_list = []
zeroes_list = []
positive_list = []
integer = input('Please enter an integer (enter to quit): ')
while integer != '':
    if int(integer)<0:
        negative_list.append(integer)
    elif int(integer) == 0:
        zeroes_list.append(integer)
    else:
        positive_list.append(integer)
    integer = input('Please enter an integer (enter to quit): ')
full_list = negative_list+zeroes_list+positive_list
for i in full_list:
    print(int(i))
