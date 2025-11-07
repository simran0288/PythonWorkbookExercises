def palindrome(string):
    palin = ''
    if len(string) <= 1:
        palin = True
    else:
        string = string.lower()
        if string[0] == string[-1]:
           palin =  palindrome(string[1:-1])
    if palin:
        return True
    else:
        return False
def main():
    string = input('Please enter a string : ')
    if palindrome(string):
      print(f'\'{string}\' is a palindrome.')
    else:
        print(f'\'{string}\' is not a palindrome.')
main()