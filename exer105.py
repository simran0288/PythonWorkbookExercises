import exer104
def arbitrary_base_to_10(number, input_base):
 if input_base<=16:
     length = len(number)
     number_in_decimal = 0
     for i in range(length):
         char = number[length-1-i]
         int_value = exer104.hex_2_int(char)
         number_in_decimal += int_value*(input_base**i)
     return number_in_decimal
 else:
     output = f'Base entered outside of the specified range of (2,16).'
     return output
def base10_to_arbitrary_base(number, output_base):
  if output_base <= 16:
    base = output_base
    result = ''
    quotient = number//base
    remainder = number % base
    remainder_string = exer104.int_2_hex(remainder)
    result += remainder_string
    number = quotient
    while quotient != 0:
        quotient = number // base
        remainder = number % base
        remainder_string = exer104.int_2_hex(remainder)
        number = quotient
        result = remainder_string + result
    return result
  else:
      output = f'Base entered outside of the specified range of (2,16).'
      return output
def from_arbitrary_to_arbitrary(number, input_base, output_base):
    base10 = arbitrary_base_to_10(number, input_base)
    base10_to_arbitrary = base10_to_arbitrary_base(base10, output_base)
    return base10_to_arbitrary

def main():
    number = input('Please enter a number: ')
    input_base = int(input('Please enter the current base of number: '))
    output_base = int(input('Please enter the base in which you want to convert the number: '))
    converted_number = from_arbitrary_to_arbitrary(number,input_base,output_base)
    print(f'The {number} in base {output_base} is {converted_number}.')
main()
