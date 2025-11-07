def write_numbers_in_english(integer):
    integer  = str(integer)
    number_in_english = ''
    if integer == '0':
        number_in_english += 'zero'
    numbers = {'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','0':''}
    tens = {'2':'twenty','3':'thirty','4':'forty','5':'fifty','6':'sixty','7':'seventy','8':'eighty','9':'ninety','0':''}
    ten_to_nineteen = {'0':'ten','1':'eleven','2':'twelve','3':'thirteen','4':'fourteen','5':'fifteen','6':'sixteen','7':'seventeen','8':'eighteen','9':'nineteen'}
    if len(integer) == 3:
                number_in_english += numbers[integer[-3]]+' hundred '
    if len(integer)>=2 and integer[-2]== '1':
                   number_in_english += ten_to_nineteen[integer[-1]]
    elif len(integer)>=2 and integer[-2] in tens:
                    number_in_english += tens[integer[-2]]+' '
                    number_in_english += numbers[integer[-1]]+ ' '
    if len(integer) == 1:
        number_in_english+= numbers[integer[-1]]+' '
    return number_in_english
def main():
    integer = int(input('Please enter an integer: '))
    print(write_numbers_in_english(integer))
if __name__ == '__main__':
    main()