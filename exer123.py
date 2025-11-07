from exer122 import pig_latin
def words(string):
    list_of_words = []
    index = 0
    last_i = 0
    for i in range(len(string)):
        if string[i] == ' ':
            element = string[index:i]
            list_of_words.append(element)
            index = i+1
            last_i = i
    for j in string:
        if j == ' ':
          last_word = string[last_i+1:len(string)]
          list_of_words.append(last_word)
          break
    else:
            list_of_words.append(string)
    return list_of_words
def pig_latin_improved(string):
    words_list = words(string)
    punctuation_marks_list = [',','.','?','!']
    for i in words_list:
        element = i
        index = words_list.index(i)
        if 'a'<=i[0]<='z' and i[-1] not in punctuation_marks_list:
            words_list[index] = pig_latin(i)
        else:
            if 'A' <= i[0] <= 'Z' and i[-1] in punctuation_marks_list:
                punctuation_mark = i[-1]
                element = element.strip('!?,.')
                element = element.lower()
                pig_latin_element = pig_latin(element)
                first_letter = pig_latin_element[0]
                first_letter_capital = first_letter.upper()
                full_word = first_letter_capital+pig_latin_element[1:]
                pig_latin_element = full_word+punctuation_mark
                words_list[index] = pig_latin_element
            elif 'A'<=i[0]<='Z':
                element = i.lower()
                pig_latin_element = pig_latin(element)
                first_letter = pig_latin_element[0]
                first_letter_capital = first_letter.upper()
                full_word = first_letter_capital+pig_latin_element[1:]
                words_list[index] = full_word
            elif i[-1] in punctuation_marks_list:
                punctuation_mark = i[-1]
                element = element.strip('!?,.')
                string_without_punc_mark = pig_latin(element)
                string = string_without_punc_mark+punctuation_mark
                words_list[index] = string
    return_string = ''
    for k in words_list:
        return_string += k+' '
    return return_string
input_string = input('Please enter a string: ')
print(pig_latin_improved(input_string))


