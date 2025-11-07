filename = '1.txt'
words = set()
try:
    file = open(filename)
    text = file.read()
    text_list = text.lower().split()
    word = 'aeiouy'
    for i in text_list:
        count_a = i.count('a')
        count_e = i.count('e')
        count_i = i.count('i')
        count_o = i.count('o')
        count_u = i.count('u')
        count_y = i.count('y')
        if count_a == count_i == count_u == count_y == count_e == count_o == 1:
                index_a = i.index('a')
                index_e = i.index('e')
                index_i = i.index('i')
                index_o = i.index('o')
                index_u = i.index('u')
                index_y = i.index('y')
                if index_a<index_e<index_i<index_o<index_u <index_y:
                    words.add(i)
    if words:
        print('The words that contain each of the vowels exactly once and in order are: ',words,sep='')
    else:
        print('No words found that contain all the vowels exactly once and in order.')

except FileNotFoundError:
    print('File not found.')