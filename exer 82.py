decimal = int(input('Please enter decimal number: '))
result = ''
quotient = decimal//2
remainder = decimal%2
result += str(remainder)
decimal = quotient
while quotient!=0:
    quotient = decimal//2
    remainder = decimal%2
    decimal = quotient
    result = str(remainder)+result
print(result)

