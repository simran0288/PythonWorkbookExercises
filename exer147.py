from exer146 import display_bingo_card
from exer146 import random_bingo_card
def winning_card(card):
    for i in range(5):
        addition = card['B'][i]+card['I'][i]+card['N'][i]+card['G'][i]+card['O'][i]
        if addition == 0:
            return True
    for j in card:
        addition = 0
        for k in range(5):
            addition += card[j][k]
        if addition == 0:
            return True
    if card['B'][0]+card['I'][1]+card['N'][2]+card['G'][3]+card['O'][4] == 0 or card['B'][4]+card['I'][3]+card['N'][2]+card['G'][1]+card['O'][0] == 0:
        return True
    else:
        return False
def main():
    card = random_bingo_card()
    display_bingo_card(card)
    card['B'][0] = 0  # First number in diagonal marked
    card['I'][1] = 0
    print()
    display_bingo_card(card)
    if winning_card(card):
     print('You Won!')
if __name__ == '__main__':
    main()
