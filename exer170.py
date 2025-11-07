import sys
if len(sys.argv)<2:
    print('No file name provided.')
else:
    functions = {}
    for i in range(1,len(sys.argv)):
      try:
        file = open(sys.argv[i])
        line = file.readline()
        j = 1
        first_letter_previous_line = ''
        while line:
            first_four = line[:4]
            if (j == 1 and first_four == 'def ') or (first_four == 'def ' and first_letter_previous_line != '#'):
                func = line[4:line.index('(')]
                functions[f'{func}: in file {sys.argv[i]}'] = f'on line {j}.'
            first_letter_previous_line = line[0]
            j += 1
            line = file.readline()
      except FileNotFoundError:
          print(f'Cannot open file {sys.argv[i]}.')
    if functions:
        print('The name of functions that are missing comments are: ')
        for j in functions:
            print(f'{j} {functions[j]}')