
def is_list_sorted(input_list):
    output_list_ascending = sorted(input_list)
    sorted_ = False
    descending_sorted = False
    if len(input_list)<2:
        return True
    for i in range(len(input_list)):
        if output_list_ascending[i] == input_list[i]:
            sorted_ = True
        else:
            sorted_ = False
    for j in range(len(input_list)):
        if output_list_ascending[-1-j] == input_list[j]:
            descending_sorted = True
        else:
             descending_sorted = False
             break
    if descending_sorted:
        return True
    elif sorted_:
        return True
    else:
        return False
def main():
    number = input('Please enter a number (Press Enter to Quit).')
    input_list = []
    while number != '':
        number = float(number)
        input_list.append(number)
        number = input('Please enter a number (Press Enter to Quit).')
    output = is_list_sorted(input_list)
    if output:
      print(f'The {input_list} list is already sorted.')
    else:
        print(f'The {input_list} list is not sorted.')
main()




