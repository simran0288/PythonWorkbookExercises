def median(a, b, c):
    if (c>=a >= b ) or (c<=a <= b ):
        med = a
    elif (c>=b >= a) or (c<=b <= a ):
        med = b
    else:
        med = c
    return med

def main():
    a = float(input('Please enter first value: '))
    b = float(input('Please enter second value: '))
    c = float(input('Please enter third value: '))
    medin = median(a, b, c)
    print(f'The median of three values entered is {medin}.')

main()
