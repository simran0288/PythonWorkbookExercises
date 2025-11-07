def tokenizing_a_string(math_expression):
    list_of_tokens = []
    operators_and_parenthesis = ['/','+','-','*','^','(',')']
    numbers_list = ['1','2','3','4','5','6','7','8','9','0']
    math_expression=math_expression.replace(' ','')
    index_list = []
    for i in range(len(math_expression)):
        if math_expression[i] in operators_and_parenthesis:
            list_of_tokens.append(math_expression[i])
        elif math_expression[i] in numbers_list:
         if i == len(math_expression)-1 and i not in index_list:
             list_of_tokens.append(math_expression[i])
         else:
           if i not in index_list:
            number = ''
            index_list.append(i)
            j = math_expression[i]
            while j not in operators_and_parenthesis:
                number = number+j
                i += 1
                index_list.append(i)
                if i>=len(math_expression):
                   break
                j = math_expression[i]
            list_of_tokens.append(number)
    return list_of_tokens
def main():
    math_exp = input('Please enter any mathematical expression: ')
    print(tokenizing_a_string(math_exp))
if __name__ == '__main__':
    main()