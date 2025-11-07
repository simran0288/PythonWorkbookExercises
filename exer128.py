def count_range(list_,mini,maxi):
    no_in_greater_list = 0
    for i in list_:
        if i >= mini and i<maxi:
            no_in_greater_list+=1
    return no_in_greater_list
def main():
    list1 = [1,2,3,4,5,6,7,8,9,10]
    min = 2
    max = 9
    print(count_range(list1,min,max))
main()

