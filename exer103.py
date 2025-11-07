from exer100 import random_password
from exer102 import good_password_or_not
def main():
    output = False
    attempts = 0
    password = ''
    while not output:
        password = random_password()
        output = good_password_or_not(password)
        attempts += 1
    print(f'The random good password is {password}.')
    print(f'The number of attempts needed to generate a good password are {attempts}.')
main()

