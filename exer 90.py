from exer89ord import number
def verse(n):
    gift = ''
    ord_n = number(n)
    ord_n_lower = str(ord_n.lower())
    first_line = f'On the {ord_n_lower} day of Christmas\nmy true love sent to me:\n'
    first = 'A partridge in a pear tree.'
    second = 'Two turtle doves,\nAnd a partridge in a pear tree.\n'
    third = 'Three French hens,\n' + second
    fourth = 'Four calling birds,\n' + third
    fifth = 'Five golden rings,\n' + fourth
    sixth = 'Six geese a-laying,\n' + fifth
    seventh = 'Seven swans a-swimming,\n' + sixth
    eighth = 'Eight maids a-milking,\n' + seventh
    ninth = 'Nine ladies dancing,\n' + eighth
    tenth = 'Ten lords a-leaping,\n' + ninth
    eleventh = 'Eleven pipers piping,\n' + tenth
    twelfth = 'Twelve drummers drumming,\n' + eleventh
    if n == 1:
        gift = first
    elif n == 2:
        gift = second
    elif n == 3:
        gift = third
    elif n == 4:
        gift = fourth
    elif n == 5:
        gift = fifth
    elif n == 6:
        gift = sixth
    elif n == 7:
        gift = seventh
    elif n == 8:
        gift = eighth
    elif n == 9:
        gift = ninth
    elif n == 10:
        gift = tenth
    elif n == 11:
        gift = eleventh
    elif n == 12:
        gift = twelfth
    full_verse = first_line+gift+'\n'
    return full_verse
for i in range(1,13):
    song = verse(i)
    print(song)
