def anagrams(string1, string2):
    characters1 = {}
    for i in string1:
        if i in characters1:
            characters1[i] += 1
        elif i not in characters1:
            characters1[i] = 1
    characters2 = {}
    for j in string2:
        if j in characters2:
            characters2[j] += 1
        elif j not in characters2:
            characters2[j] = 1
    if characters1 == characters2:
              return True
    else:
             return False
string1 = input('Please enter any word: ')
string2 = input('Please enter another word: ')
if anagrams(string1,string2):
    print('The two words are anagrams.')
else:
    print('The two words are not anagrams.')