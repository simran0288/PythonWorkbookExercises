def formatting_a_list(list_of_strings):
         if len(list_of_strings)>2:
             last_index_for_inserting_comma = len(list_of_strings)-2
             for j in range(last_index_for_inserting_comma):
                 element = list_of_strings[j]
                 element_with_comma = element+','
                 list_of_strings[j] = element_with_comma
         if len(list_of_strings)>1:
             list_of_strings.insert(len(list_of_strings)-1,'and')
         string = ''
         for i in list_of_strings:
             string +=  f' {i} '
         return string
def main():
    list_of_strings = []
    string = input('Please enter any item: ')
    while string!= '':
        list_of_strings.append(string)
        string = input('Please enter any item: ')
    print(list_of_strings)
    print(formatting_a_list(list_of_strings))
main()