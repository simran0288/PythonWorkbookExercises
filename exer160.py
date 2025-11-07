from exer117 import only_words
filename = '2.txt'
try:
    file = open(filename)
    text = file.read()
    words_list = only_words(text)
    not_follow_rule = set()
    follow_rule = set()
    for i in words_list:
             for j in range(len(i)):
              element = i
              if element[j] == 'i':
                try:
                    if element[j+1]=='e':
                        try:
                            if element[j-1] == 'c':
                                not_follow_rule.add(i)
                            elif element[j-1]!='c':
                                follow_rule.add(i)
                        except IndexError:
                            follow_rule.add(i)
                    elif element[j-1]=='e':
                        try:
                            if element[j-2] == 'c':
                                follow_rule.add(i)
                            elif element[j-2]!='c':
                                not_follow_rule.add(i)

                        except IndexError:
                            not_follow_rule.add(i)
                except IndexError:
                    continue
    print('List of words that follow the rule:  ',follow_rule)
    print('List of words that violate the rule: ',not_follow_rule)
    print(f'Number of words that follow the rule are {len(follow_rule)}')
    print(f'Number of words that violate the rule are {len(not_follow_rule)}')

except FileNotFoundError:
    print('Cannot open file.')


