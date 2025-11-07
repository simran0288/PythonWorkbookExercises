from exer117 import only_words
def word_by_word_palindrome(string):
    string = string.lower()
    list_of_words = only_words(string)
    palindrome = False
    j = 0
    while j<=((len(list_of_words)-1)/2):
        for i in list_of_words:
            if i == list_of_words[len(list_of_words)-1-j]:
                palindrome = True
            else:
                palindrome = False
            j += 1
    return palindrome
def main():
    string = input('Please enter a string: ')
    output = word_by_word_palindrome(string)
    if output:
        print('It is a word by word palindrome.')
    else:
        print('It is not a word by word palindrome.')
main()