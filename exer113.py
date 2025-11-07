words_list = []
words = input('Please enter a word: ')
while words !='':
    if words in words_list:
        words = input('Please enter a word: ')
        continue
    else:
     words_list.append(words)
    words = input('Please enter a word: ')
for i in words_list:
    print(i)