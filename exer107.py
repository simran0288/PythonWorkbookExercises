def fraction_to_lowest_terms(numerator,denominator):
 if numerator == 0:
     return 0
 if numerator <= denominator:
    greatest_common_divisor = numerator
 else:
     greatest_common_divisor = denominator
 while numerator % greatest_common_divisor != 0 or denominator % greatest_common_divisor != 0:
     greatest_common_divisor = greatest_common_divisor - 1
 numerator_lowest_term = int(numerator/greatest_common_divisor)
 denominator_lowest_term = int(denominator/greatest_common_divisor)
 return f'{numerator_lowest_term:d}/{denominator_lowest_term:d}'
def main():
    numerator = int(input('Please enter the numerator(only positive integers are valid): '))
    denominator = int(input('Please enter the denominator(only positive integers are valid): '))
    output = fraction_to_lowest_terms(numerator,denominator)
    print(f'The fraction in its lowest form is equal to {output}.')
main()

