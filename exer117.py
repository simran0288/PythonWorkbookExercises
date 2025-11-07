def only_words(string):
    list_of_words = []
    list_of_separators = ['=',' ', '.', '\'', '?', '!', ':', ';', '"', ',', '(', ')', '[', ']', '{', '}', '-', '_',
                          '...', '/', '\\', '&', '*', '@', '#', '$', '%', '^', '~', '+', '-', '<', '>', '|', '`', '\n']
    index = 0
    last_word = ''
    for i in range(len(string)):
        if string[i] in list_of_separators:
         element = string[index:i]
         if element:
             list_of_words.append(element)
         index = i+1
         last_i = i
         last_word = string[last_i:len(string)]
    if last_word and last_word not in list_of_separators:
        list_of_words.append(last_word)
    return list_of_words
def main():
    string = input('Please enter a string: ')
    output = only_words(string)
    print(output)
if __name__ == '__main__':
    main()