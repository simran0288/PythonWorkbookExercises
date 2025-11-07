def roman_numerals(numeral):
    roman_dict = {'M':1000,'D':500,'C':100,'L':50,'X':10,'V':5,'I':1}
    if not numeral:
        return 0
    else:
        value = 0
        if len(numeral) == 1:
            value += roman_dict[numeral]
        else:
            current_numeral_value = roman_dict[numeral[0]]
            next_numeral_value = roman_dict[numeral[1]]
            if current_numeral_value>=next_numeral_value:
                value += current_numeral_value + roman_numerals(numeral[1:])
            else:
                new_value = next_numeral_value-current_numeral_value
                value += new_value+roman_numerals(numeral[2:])
        return value
def main():
    numeral = input('Please enter a Roman numeral: ')
    print(f'The value of {numeral} is {roman_numerals(numeral)}.')
main()