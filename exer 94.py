def triangle(a,b,c):
    if (a >= b+c) or (b>= a+c) or (c >= a+b):
        result = False
    elif a<=0 or b <= 0 or c <= 0:
        result = False
    else:
        result = True
    return result
def main():
    a = float(input('Please enter the length of first side: '))
    b = float(input('Please enter the length of second side: '))
    c = float(input('Please enter the length of third side: '))
    output = triangle(a,b,c)
    print(output)
main()