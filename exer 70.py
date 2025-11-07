##
# Compute the parity bit using even parity for sets of 8 bits entered by the user. #
# Read the first line of input
parity_bit = input(f'Please enter parity bit of 8 bits (Press enter to quit): ')
while parity_bit!="":
    ones = parity_bit.count('1')
    zeroes = parity_bit.count('0')
    if ones+zeroes== 8 and len(parity_bit)==8:
     if ones%2==0:
        output = 0
     else:
        output = 1
     print(f'The parity bit should be: {output}')
    else:
     print(f'Please enter valid string of 8 bits using only 0 and 1')
    parity_bit = input(f'Please enter parity bit of 8 bits (Press enter to quit): ')

