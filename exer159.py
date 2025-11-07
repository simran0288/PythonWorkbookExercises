from random import shuffle
from exer117 import only_words
filename = '2.txt'
try:
        file = open(filename)
        text = file.read()
        file.close()
        valid_words_list = []
        list_of_words = only_words(text)
        password = ''
        for i in list_of_words:
            if len(i)>=3:
                valid_words_list.append(i)
        while not 8<=len(password)<=10:
            shuffle(valid_words_list)
            first_word = valid_words_list[0].capitalize()
            second_word = valid_words_list[1].capitalize()
            password = first_word+second_word
        print(password)
except FileNotFoundError:
    print('Cannot open file.')