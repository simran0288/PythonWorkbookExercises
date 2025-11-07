def remove_outliers(list_of_values, non_negative_integer):
    orig_list = []
    for i in range(0, len(list_of_values)):
        element = list_of_values[i]
        orig_list.append(element)
    orig_list.sort()
    for j in range(0,non_negative_integer):
     if j<len(orig_list):
        min_value = orig_list[0]
        max_value = orig_list[len(orig_list)-1]
        orig_list.remove(min_value)
        orig_list.remove(max_value)

    return orig_list
def main():
    list_of_values = []
    values = input('Please enter a value to add to list (0 to quit): ')
    while values!= '':
        list_of_values.append(values)
        values = input('Please enter a value to add to list (0 to quit): ')
    if len(list_of_values) < 4:
        print("Entered list is very small.")
        exit()
    n = 2
    output = remove_outliers(list_of_values, n)
    print(f'List with outliers removed: {output}')
    print(f'Original list: {list_of_values}.')
main()