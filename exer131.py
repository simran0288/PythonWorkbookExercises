from exer129 import tokenizing_a_string
from exer130 import unary_operator
from exer96 import is_integer
def precedence(s):
    if s == '+' or s == '-':
        integer_ = 1
    elif s == '*' or s == '/':
        integer_ = 2
    elif s == '^':
        integer_ = 4
    elif s == 'u-' or s == 'u+':
        integer_ = 3
    else:
        integer_ = -1
    return integer_
def infix_to_postfix(infix_expression_list):
    operators_list = []
    postfix_list = []
    operators = ['/','+','-','*','^','(',')','u-','u+']

    for i in range(len(infix_expression_list)):
        element = infix_expression_list[i]
        if is_integer(element):
            postfix_list.append(element)

        if element in operators and element != '(' and element!= ')':
            while len(operators_list) >= 1 and operators_list[-1] != '(' and \
                precedence(element)<precedence(operators_list[-1]):
                last_item_operators = operators_list[-1]
                operators_list.pop()
                postfix_list.append(last_item_operators)
            operators_list.append(element)
        if element == '(':
            operators_list.append(element)
        if element == ')':
            while operators_list[-1] != '(':
                last_item_operators = operators_list[-1]
                operators_list.remove(last_item_operators)
                postfix_list.append(last_item_operators)
            operators_list.remove('(')
    while len(operators_list) >= 1:
        last_item_operators = operators_list[-1]
        operators_list.pop()
        postfix_list.append(last_item_operators)
    return postfix_list
def main():
    infix_expression = input('Please enter a math expression: ')
    infix_expression_tokens = tokenizing_a_string(infix_expression)
    infix_expression_list = unary_operator(infix_expression_tokens)
    print(infix_to_postfix(infix_expression_list))
if __name__ == '__main__':
    main()