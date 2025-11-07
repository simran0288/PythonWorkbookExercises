import sys
from exer117 import only_words
misspelled = set()
good_words_set = set()
checker_file = open('2.txt')
good_text = checker_file.read().lower()
checker_file.close()
if len(sys.argv) != 2:
    print('No filename provided.')
else:
    try:

                input_file = open(sys.argv[1])
                text = input_file.read().lower()
                input_file.close()
                check_words = only_words(text)
                good_words = only_words(good_text)
                for j in good_words:
                    good_words_set.add(j)
                for i in check_words:
                    if i not in good_words_set:
                        misspelled.add(i)
                print(f'The words that have been misspelled in this file are: \n {misspelled}')
    except FileNotFoundError:
        print(f'Cannot open file {sys.argv[1]}.')

