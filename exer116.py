from exer115 import proper_divisor
def perfect_numbers(n):
    list_of_divisors = proper_divisor(n)
    summ = 0
    for i in list_of_divisors:
        summ+=i
    if summ == n:
        perfect_number = True
    else:
        perfect_number = False
    return perfect_number
def main():
    list_ = []
    for i in range(1,10001):
        output = perfect_numbers(i)
        if output:
            print(i)
main()

