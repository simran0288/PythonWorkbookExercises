from random import shuffle
from exer146 import random_bingo_card, display_bingo_card
from exer147 import winning_card

def play_bingo():
 list_calls = []
 for i in range(1,76):
    list_calls.append(i)
 #for j in range(16,31):
    #list_calls.append('I'+str(j))
 #for k in range(1,16):
   # list_calls.append('N'+str(k))
 #for l in range(1,16):
   # list_calls.append('G'+str(l))
 #for m in range(1,16):
    #list_calls.append('O'+str(m))
 shuffle(list_calls)
 #print(list_calls)
 card = random_bingo_card()
 #display_bingo_card(card)
 j = 0
 while not winning_card(card) and j <= 75:
     number_winning = list_calls[j]
     if number_winning in card['B']:
         index = card['B'].index(number_winning)
         card['B'][index] = 0
     elif number_winning in card['I']:
         index = card['I'].index(number_winning)
         card['I'][index] = 0
     elif number_winning in card['N'] :
         index = card['N'].index(number_winning)
         card['N'][index] = 0
     elif number_winning in card['G']:
         index = card['G'].index(number_winning)
         card['G'][index] = 0
     elif number_winning in card['O']:
         index = card['O'].index(number_winning)
         card['O'][index] = 0
     j += 1
 number_of_calls = j
 return number_of_calls
call_list = []
for i in range(1000):
    call_list.append(play_bingo())
average = sum(call_list)/1000
#print(call_list)
print('min = ',min(call_list))
print('max = ',max(call_list))
print('average = ',average)
