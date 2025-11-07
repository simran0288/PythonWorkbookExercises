orig_list = []
integer = int(input('Enter an integer (0 to quit): '))
while integer != 0:
    orig_list.append(integer)
    integer = int(input('Enter an integer (0 to quit): '))
orig_list.sort()
print(f'Sorted list = {orig_list}')