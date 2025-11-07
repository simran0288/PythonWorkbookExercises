from random import randint
def random_bingo_card():
    list_b = []
    list_i = []
    list_n = []
    list_g = []
    list_o = []
    while len(list_b)<5:
        number = randint(1,15)
        if number not in list_b:
            list_b.append(number)
    while len(list_i)<5:
        number = randint(16,30)
        if number not in list_i:
            list_i.append(number)
    while len(list_n)<5:
        number = randint(31,45)
        if number not in list_n:
            list_n.append(number)
    while len(list_g)<5:
        number = randint(46,60)
        if number not in list_g:
            list_g.append(number)
    while len(list_o)<5:
        number = randint(61,75)
        if number not in list_o:
            list_o.append(number)
    card = {'B':list_b,'I':list_i,'N':list_n,'G':list_g,'O':list_o}
    return card
def display_bingo_card(card):
    print(f'B    I    N    G    O')
    for i in range(5):
        print(f'{card["B"][i]:<5d}{card["I"][i]:<5d}{card["N"][i]:<5d}{card["G"][i]:<5d}{card["O"][i]:<5d}')
