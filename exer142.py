def unique_characters(string):
    characters = {}
    for i in string:
        if i in characters:
            characters[i] += 1
        elif i not in characters:
            characters[i] = 1
    return len(characters)
string = input('Please enter any sentence: ')
print(f'This sentence has {unique_characters(string)} unique character/s.')