#Words like first, second and third are referred to as ordinal numbers.
# In this exercise, you will write a function that takes an integer as its only parameter
# and returns a string containing the appropriate English ordinal number as its only result.
# Your function must handle the integers between 1 and 12 (inclusive).
# It should return an empty string if the function is called with an argument outside of this range.
# Include a main program that demonstrates your function by displaying each integer from 1 to 12
# and its ordinal number.
# Your main program should only run when your file has not been imported into another program
def number(n):
    if n == 1:
        ordinal = 'First'
        return ordinal

    elif n == 2:
        ordinal = 'Second'
        return ordinal

    elif n == 3:
        ordinal = 'Third'
        return ordinal

    elif n == 4:
        ordinal = 'Fourth'
        return ordinal

    elif n == 5:
        ordinal = 'Fifth'
        return ordinal

    elif n == 6:
        ordinal = 'Sixth'
        return ordinal

    elif n == 7:
        ordinal = 'Seventh'
        return ordinal

    elif n == 8:
        ordinal = 'Eighth'
        return ordinal

    elif n == 9:
        ordinal = 'Ninth'
        return ordinal

    elif n == 10:
        ordinal = 'Tenth'
        return ordinal

    elif n == 11:
        ordinal = 'Eleventh'
        return ordinal

    elif n == 12:
        ordinal = 'Twelfth'
        return ordinal

def main():
    integer = int(input(f'Please enter an integer from range [1,12]: '))
    if 1<=integer<=12:
     print(f'The ordinal number for the integer entered is {number(integer)}')
    else:
     print(f'')
if __name__ == '__main__':
    main()