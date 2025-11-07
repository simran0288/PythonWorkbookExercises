string = input('Please enter a sentence: ')
string = string.lower().strip()
string = string.replace(',','').replace('!','').replace(':','')\
    .replace('*','').replace('?','').replace(' ','').replace('\'','')
length = len(string)-1
palindrome = ''

for i in range (int(length/2)):
    if string[i] == string[length]:
        length -= 1
        palindrome = 'yes'
    else:
        palindrome = ''

if palindrome:
    print(f'The entered string is a palindrome.')
else:
    print('The entered string is not a palindrome.')
