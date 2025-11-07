def unary_operator(list_of_tokens):
    operators_and_parenthesis = ['/','+','-','*','^','(',')']
    for i in range(len(list_of_tokens)):

        if list_of_tokens[i] in ['+','-']:
            if i == 0:
                if list_of_tokens[i] == '+':
                    list_of_tokens[i] = 'u+'
                elif list_of_tokens[i] == '-':
                    list_of_tokens[i] = 'u-'
            else:
                    if list_of_tokens[i-1] in operators_and_parenthesis:
                        if list_of_tokens[i] == '+':
                            list_of_tokens[i] = 'u+'
                        elif list_of_tokens[i] == '-':
                            list_of_tokens[i] = 'u-'
    return list_of_tokens
def main():
    list_ = ['1', '3', '4', '-', '+', '9', '*', '8', '-', '(']
    print(unary_operator(list_))
if __name__ == '__main__':
    main()