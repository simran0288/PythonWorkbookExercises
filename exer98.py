def prime(n):
    prime_number = True
    i = 2
    if n <= 1:
       prime_number = False
    while i<n:
        if n%i != 0:
            prime_number = True
            i += 1
        elif n%i == 0:
            prime_number = False
            i = i+n
    return prime_number
def main():
    n = int(input('Please enter an integer: '))
    output = prime(n)
    if output:
        print(f'{n} is a prime number.')
    else:
        print(f'{n} is not a prime number.')
if __name__ == '__main__':
    main()
