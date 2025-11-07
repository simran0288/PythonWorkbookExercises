from exer117 import only_words
filename = 'chemicals.txt'
try:
    file = open(filename)
    diction = {}
    text = file.read()
    file.seek(0,0)
    lines = file.readlines()
    file.close()
    while True:
        input_value = input('Please enter number of protons or name or symbol of element(Press enter to quit): ')
        words_list = only_words(text)
        if input_value in words_list:
                     index = words_list.index(input_value)

                     try:
                            input_value = int(input_value)
                            if 1 <= input_value <= len(lines):
                             print(words_list[index + 1], words_list[index + 2], 'has provided number of protons.')
                     except ValueError:
                      try:
                        if 1<=int(words_list[index-1])<=len(lines):
                            print(f'The number of protons in {words_list[index+1]} are {words_list[index-1]}.')
                      except ValueError:
                            print(f'The number of protons in {input_value} are {words_list[index-2]}.')
        else:
                        print('No element exists for the name, symbol or number of protons entered.')
except FileNotFoundError:
                print('Cannot open file.')

