def is_sublist(list1_larger,list2_smaller):
    sublists = []

    if list1_larger == list2_smaller:
        return True
    elif list2_smaller == []:
        return True
    else:
       for i in range(0,len(list1_larger)):
        n = len(list1_larger)
        while n >0:
         sublist = list1_larger[i:n]
         sublists.append(sublist)
         n -= 1
       print(sublists)
       for j in sublists:
           if list2_smaller == j:
               return True
list1 = [1,2,3,4,5,6,7]
list2 = [1,2,3]
output = is_sublist(list1,list2)
if output:
    print('hi')





