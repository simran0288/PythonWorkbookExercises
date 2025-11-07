from random import randint

def two_dice_simulation():
    dice1 = randint(1,6)
    dice2 = randint(1,6)
    total = dice1+dice2
    return total
def main():
    diction = {2:0,3:0,4:0,5:0,6:0,7:0,8:0,9:0,10:0,11:0,12:0}
    for i in range(1000):
        total = two_dice_simulation()
        diction[total] += 1
    probability = {2:1/36,3:2/36,4:3/36,5:4/36,6:5/36,7:6/36,8:5/36,9:4/36,10:3/36,11:2/36,12:1/36}
    heading1 = 'Total'
    heading2 = ('Simulated '
                'Percent')
    heading3 = ('Expected '
                'Percent')
    print(f'{heading1:<8s}{heading2:<18s}{heading3:<18s}')
    simulated = {}
    for k in diction:
        simulated[k] = diction[k]/1000*100
    for j in diction:
        print(f'{j:<8d}{simulated[j]:<18.2f}{probability[j]*100:<18.2f}')
if __name__ == '__main__':
    main()
