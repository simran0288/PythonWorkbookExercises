filename = input('Please enter the name of the file: ')
try:
    file = open(filename)
    text = file.read()
    sentence = text.lower()
    file.close()
    index = 0
    list_of_separators = [' ', '.', '\'', '?', '!', ':', ';', '"', ',', '(', ')', '[', ']', '{', '}', '-', '_',
                          '...', '/', '\\', '&', '*', '@', '#', '$', '%', '^', '~', '+', '-', '<', '>', '|', '`','\n']
    # initiate variable extracted_words_from_sentence_removing_sep as empty list
    extracted_words_from_sentence_removing_sep = []
    # set variable last_word_for_extracted_words_list as empty
    last_word_for_extracted_words_list = ''
    for l in range(len(sentence)):
        # if character of sentence is a separator
        if sentence[l] in list_of_separators:
            # extract element from the sentence by removing separator
            element = sentence[index:l]
            # append the element to list extracted_words_from_sentence_removing_sep if element is not empty
            if element:
                extracted_words_from_sentence_removing_sep.append(element)
            # next element starts from the index next to the separator so we set index variable = l+1
            index = l + 1
            # last word for this list will be the word from index next to the separator upto the last index
            last_word_for_extracted_words_list = sentence[l + 1:len(sentence)]
    if last_word_for_extracted_words_list:
        extracted_words_from_sentence_removing_sep.append(last_word_for_extracted_words_list)
    diction = {}
    for i in extracted_words_from_sentence_removing_sep:
         if i in diction:
             diction[i] += 1
         else:
             diction[i] = 1
    occurrence = 1
    for j in diction:
        if diction[j] >= occurrence:
            occurrence = diction[j]
    print(f'The frequency of word/s that occurred most in this file is {occurrence}.')
    print('The word(s) that occur most in this file is/are: ')
    for k in diction:
        if diction[k] == occurrence:
            print(k)
    print(diction)
except:
    print('Cannot open file.')