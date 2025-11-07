def good_password_or_not(password):
    length = len(password)
    good_password = False
    if length >= 8:
        for i in password:
            if 'A'<=i<='Z':
                for j in password:
                 if 'a'<=j<='z':
                  for k in password:
                    if '0'<=k<='9':
                        good_password = True
    return good_password
def main():
    password = input('Please enter a password: ')
    output = good_password_or_not(password)
    if output:
        print(f'The entered password is a good password.')
    else:
        print('The entered password is not good.')
if __name__ == '__main__':
    main()