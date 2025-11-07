input_file = input('Please enter the name of file: ')
output_file = input('Please enter the new name which you want to give the file after removing comments: ')
try:
    file = open(input_file)
    lines = file.readlines()
    for i in range(len(lines)):
        for j in lines[i]:
            if j == '#':
                index = lines[i].index(j)
                lines[i] = lines[i][:index]+'\n'

    file = open(output_file,'w')
    for k in lines:
      if k:
        k = k.rstrip()
        file.write(k)
        file.write('\n')
    file = open(output_file)
    for l in file:
        print(l,end='')
except FileNotFoundError:
    print('Cannot open file.')