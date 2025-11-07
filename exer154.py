import sys
if len(sys.argv) == 2:
 try:
    file = open(sys.argv[1])
    text = file.read()
    file.close()
    diction = {}
    text = text.lower()
    value = 1
    for i in text:
        if 'a'<=i<='z':
            if i in diction:
                diction[i] += 1
            else:
                diction[i] = 1
    for j in diction:
        print(f'{j} occurred {diction[j]} times.')
 except FileNotFoundError:
    print('Cannot open provided file.')
else:
    print('No file name provided.')