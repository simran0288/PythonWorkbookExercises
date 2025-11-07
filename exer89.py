ord = ''

def ordinal(a):
    if a == 1:
        ord = 'first'
    elif a == 2:
        ord = 'second'
    elif a == 3:
        ord = 'third'
    elif a == 4:
        ord = 'fourth'
    elif a == 5:
        ord = 'fifth'
    elif a == 6:
        ord = 'sixth'
    elif a == 7:
        ord = 'seventh'
    elif a == 8:
        ord = 'eighth'
    elif a == 9:
        ord = 'ninth'
    elif a == 10:
        ord = 'tenth'
    elif a == 11:
        ord = 'eleventh'
    elif a == 12:
        ord = 'twelfth'
    else:
        ord = ''
    return ord

def main():
    a = int(input('Please enter an integer from 1 to 12: '))
    ord = ordinal(a)
    if ord != '':
        print(f'The ordinal number for {a} is {ord}.')
    else:
        print('Invalid input. Please enter a number between 1 and 12.')

if __name__ == "__main__":
    main()
