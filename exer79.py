m = int(input('Please enter the first positive integer: '))
n = int(input('Please enter the second positive integer: '))
if m <= n:
    d = m
elif n < m:
    d = n
else:
    d = n
while m % d != 0 or n % d != 0:
    d = d - 1
print(f'The greatest common divisor of {m} and {n} is {d}.')
