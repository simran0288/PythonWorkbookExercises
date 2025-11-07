from random import randrange
total_flips = 0
for i in range(1,11):
    flip = randrange(0,2)
    count = 1
    consecutive_count = 1
    if flip == 0:
        flip_name = 'T'
    else:
        flip_name = 'H'
    print(flip_name,end=' ')
    while consecutive_count<3:
        new_flip = randrange(0, 2)
        count += 1
        if new_flip == flip:
            consecutive_count += 1
        else:
            consecutive_count = 1
        if new_flip == 0:
            new_flip_name = 'T'
        else:
            new_flip_name = 'H'
        print(new_flip_name, end=' ')
        flip = new_flip
    total_flips += count
    print('(',count , ' flips)',sep='')
average_flips = total_flips/10
print(f'On average, {average_flips} flips were needed.')
