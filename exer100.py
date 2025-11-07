from random import randrange
def random_password():
    password = ''
    length = randrange(7,11)
    for i in range(0,length):
        i = randrange(33,127)
        character = chr(i)
        password =  password+character
    return password
def main():
    output = random_password()
    print('Your random password is',output)
if __name__ == '__main__':
    main()