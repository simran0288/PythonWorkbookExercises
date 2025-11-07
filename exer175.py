def decimal_to_binary(decimal_number):
    if decimal_number == 0:
        return '0'
    if decimal_number == 1:
        return '1'
    else:
        quotient = decimal_number//2
        remainder = decimal_number%2
        return decimal_to_binary(quotient)+str(remainder)
print(decimal_to_binary(2))

