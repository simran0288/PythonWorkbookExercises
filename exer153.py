filename = input('Please enter the name of file: ')
try:
    file = open(filename)
    text = file.read()
    file.close()
    longest_word_length = 1
    words_list = []
    start_index = 0
    for i in range(len(text)):
        if text[i] == ' ' or text[i]=='\n':
            element = text[start_index:i]
            start_index = i+1
            words_list.append(element)
    last_word = text[start_index:len(text)]
    words_list.append(last_word)
    for j in words_list:
        if len(j)>= longest_word_length:
            longest_word_length = len(j)
    print(f'The length of longest word is {longest_word_length}')
    print(f'The longest word in this file is: ')
    for k in words_list:
        if len(k)==longest_word_length:
            print(k)

except FileNotFoundError:
    print('Given file does not exist.')


