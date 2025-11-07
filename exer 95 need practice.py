def capitalize(s):
    removed_spaces_string = s.strip(' ')
    first_letter = removed_spaces_string[0]
    capitalized_first_letter = removed_spaces_string[0].upper()
    newest_string = s
    for i in range(0,len(newest_string)):
        i = newest_string[i]
        if i == '.':
            index = newest_string.index(i)
            if index+1<len(newest_string):
             while newest_string[index+1] == ' ':
                index += 1
             second = newest_string[index+1]
             newest_string = newest_string.replace(second,second.upper(), 1)
        if i == '!':
            index = newest_string.index(i)
            if index+1<len(newest_string):
             while newest_string[index + 1] == ' ':
                index += 1
             third = newest_string[index + 1]
             newest_string = newest_string.replace(third, third.upper(), 1)
        if i == '?':
            index = newest_string.index(i)
            if index+1<len(newest_string):
                while newest_string[index + 1] == ' ':
                 index += 1
                fourth = newest_string[index + 1]
                newest_string = newest_string.replace(fourth, fourth.upper(), 1)
        if i == 'i':
            index = newest_string.index(i)
            if newest_string[index-1] == ' ':
                if newest_string[index+1] == ' ':
                    newest_string = newest_string.replace('i', 'I')
                if newest_string[index+1] == '.':
                    newest_string = newest_string.replace('i', 'I')
                if newest_string[index+1] == '!':
                    newest_string = newest_string.replace('i', 'I')
                if newest_string[index+1] == '?':
                    newest_string = newest_string.replace('i', 'I')
                if newest_string[index+1] == '\'':
                    newest_string = newest_string.replace('i', 'I')


    newest_string = newest_string.replace(first_letter,capitalized_first_letter, 1)
    return newest_string


def main():
    s = input('Please enter a string: ')
    new_string = capitalize(s)
    print(new_string)
main()