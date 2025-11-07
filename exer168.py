import sys
from exer117 import only_words
repeated_words = {}
if len(sys.argv) != 2:
    print('No file name provided.')
else:
             try:
                    file = open(sys.argv[1])
                    lines_list = file.readlines()
                    number_of_lines = len(lines_list)
                    file.seek(0,0)
                    for i in range(1,number_of_lines+1):
                        line = file.readline().lower()
                        first_line_words = only_words(line)
                        if i>1 and first_line_words:
                            first_word = first_line_words[0]
                            if first_word == last_word:
                                if last_word not in repeated_words:
                                    repeated_words[last_word] = f'{i-1} and {i}'
                                else:
                                    repeated_words[last_word] = f'{repeated_words[last_word]} , {i-1} and {i}'
                        if first_line_words:
                         last_word = first_line_words[-1]
                        for j in range(len(first_line_words)-1):
                            if first_line_words[j] == first_line_words[j+1]:
                                if first_line_words[j] not in repeated_words:
                                  repeated_words[first_line_words[j]] = i
                                else:
                                    repeated_words[first_line_words[j]] = f'{repeated_words[first_line_words[j]]}, {i}'
                    if repeated_words:
                            print(f'The repeated words in this file are: ')

                            for m in repeated_words:
                                print(f'\'{m}\' in line {repeated_words[m]}')
                    else:
                            print('No repeated words found in the given file')
             except FileNotFoundError:
                    print('Cannot open file.')