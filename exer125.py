from random import randint
def create_deck():
    suits = ['s','h','d','c']
    values = ['2','3','4','5','6','7','8','9','T','J','Q','K','A']
    cards_list = []
    for i in suits:
        for j in values:
            card = j+i
            cards_list.append(card)
    return cards_list
def shuffle():
    cards_list = create_deck()
    for i in cards_list:
        index = cards_list.index(i)
        random_index = randint(index,len(cards_list)-1)
        random_index_element = cards_list[random_index]
        cards_list[random_index] = i
        cards_list[index] = random_index_element
    return cards_list
def main():
    print('Original deck: ',create_deck())
    print('Shuffled deck: ', shuffle())
if __name__ == '__main__':
    main()