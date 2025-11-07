def precedence(s):
    if s == '+' or s == '-':
        integer = 1
    elif s == '*' or s == '/':
        integer = 2
    elif s == '^':
        integer = 3
    else:
        integer = -1
    return integer
def main():
    s = input('Please enter an operator: ')
    output = precedence(s)
    if output == -1:
        print('The input was not an operator.')
    else:
        print('The operator\'s precedence is ', output,'.',sep='')
if __name__ == '__main__':
    main()
