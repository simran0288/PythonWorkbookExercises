def all_sublists(input_list):
    list_ = []
    empty_list = []
    list_.append(empty_list)
    for i in range(0, len(input_list)):
        n = len(input_list)
        while n > 0 and i<=n:
            sublist = input_list[i:n]
            if sublist:
             list_.append(sublist)
            n -= 1

    return list_
list1 = [2,3,4,5,6,7]
print(all_sublists(list1))