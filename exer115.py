def proper_divisor(n):
    list_of_divisors = []
    m = 1
    while m <n:
        if n%m == 0:
            list_of_divisors.append(m)
        m +=1
    return list_of_divisors
def main():
    n = int(input('Please enter a positive integer: '))
    output = proper_divisor(n)
    print(f'Proper divisors of {n} are: ')
    for i in output:
        print(i)
if __name__ == '__main__':
    main()
