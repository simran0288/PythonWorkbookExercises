from exer117 import only_words
def pig_latin(string):
    words_list = only_words(string)
    vowels = ['a','e','i','o','u']
    for i in words_list:
        element = i
        if element[0] in vowels:
            index_of_element = words_list.index(element)
            words_list[index_of_element] = element+'way'
        else:
            for j in element:
                if j in vowels:
                    element_index = words_list.index(i)
                    index_of_vowel = element.index(j)
                    removed_letters = element[:index_of_vowel]
                    element = element[index_of_vowel:]
                    words_list[element_index] = element+removed_letters+'ay'
                    break
            else:
                element_index = words_list.index(i)
                words_list[element_index] = element+'ay'

    string = ''
    for k in words_list:
        string += f'{k}'
    return string
def main():
    string = input('Please enter a line of text: ')
    output = pig_latin(string)
    print(f'The text transferred to pig latin is:{output}')
if __name__ == '__main__':
    main()
