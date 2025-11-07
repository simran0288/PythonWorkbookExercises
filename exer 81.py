binary = input('Please enter a binary number: ')
decimal = 0
length = len(binary)
for i in range (0,len(binary)):
    decimal += int(binary[length-1]) * 2**i
    length -= 1
print(f'{binary} in decimal is {decimal}.')
