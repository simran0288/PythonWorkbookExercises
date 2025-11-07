def hex_2_int(hex_number):
    if '0'<=hex_number<='9':
        return int(hex_number)
    elif hex_number in ['A','a']:
        return 10
    elif hex_number in ['B','b']:
        return 11
    elif hex_number in ['C','c']:
        return 12
    elif hex_number in ['D','d']:
        return 13
    elif hex_number in ['E','e']:
        return 14
    elif hex_number in ['F','f']:
        return 15
    else:
        print('The input was out of expected range.')
def int_2_hex(integer):
    if 0<=integer<=9:
        return str(integer)
    elif integer == 10:
        return 'A'
    elif integer == 11:
        return 'B'
    elif integer == 12:
        return 'C'
    elif integer == 13:
        return 'D'
    elif integer == 14:
        return 'E'
    elif integer == 15:
        return 'F'
    else:
        print('The input was out of expected range.')
