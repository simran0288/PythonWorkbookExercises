from exer131 import infix_to_postfix
from exer129 import tokenizing_a_string
from exer130 import unary_operator
from exer96 import is_integer
def evaluate_postfix(token_list):
    values = []
    binary = ['-','+','/','*','^']
    for i in range(len(token_list)):
        token = token_list[i]
        if is_integer(token):
            print(token)
            token = int(token)
            values.append(token)
            print(1, values)

        elif token == 'u-':
            end_value = values[-1]
            values.remove(end_value)
            negated = -end_value
            values.append(negated)
            print('2' , values)

        elif token in binary:
            right = values[-1]
            values.remove(right)
            left = values[-1]
            values.remove(left)
            if token == '+':
                result = left+right
            if token == '-':
                result = left-right
            if token == '*':
                result = left*right
            if token == '/':
                result = left/right
            if token == '^':
                result = left**right
            values.append(result)
            print(3, values)
    return values[0]
def main():
    infix_expression = input('Please enter a math expression: ')
    infix_expression_tokens = tokenizing_a_string(infix_expression)
    infix_expression_list = unary_operator(infix_expression_tokens)
    print('infix_expression_list' , infix_expression_list)
    to_postfix = infix_to_postfix(infix_expression_list)
    print('infix_to_postfix' , to_postfix)
    evaluate = evaluate_postfix(to_postfix)
    print(evaluate)
if __name__ == '__main__':
    main()