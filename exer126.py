from exer125 import shuffle
def deal(no_of_hands,cards_per_hand,deck_):
    new_list = []
    deck_removed_list = []
    for m in deck_:
        deck_removed_list.append(m)
    for i in range(no_of_hands):
        each_player_list = []
        for j in range(cards_per_hand):
            index = i+(no_of_hands*j)
            cards_ = deck_[index]
            each_player_list.append(cards_)
            deck_removed_list.remove(cards_)
        new_list.append(each_player_list)

    return new_list, deck_removed_list
no = 4
cards = 5
deck = shuffle()

print(deck)
print(deal(no,cards,deck))

