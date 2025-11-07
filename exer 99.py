from exer98 import prime
def next_prime(number):
    next_number = number+1
    output = prime(next_number)
    while not output:
        next_number += 1
        output = prime(next_number)
    return next_number
def main():
    number = int(input('Please enter an integer: '))
    next_prime_number = next_prime(number)
    print(f'The first prime number larger than {number} is {next_prime_number}.')
main()