filename = '1.txt'
width = 50

text = ''
try:
    file = open(filename)
    text = file.read()
    file.close()
    text = text.split()
    line = ''
    for i in text:
                 if line:
                  new_line = f'{line} {i}'
                 else:
                     new_line = i
                 if len(new_line)<=width:
                    line = new_line
                 else:
                      print(line)
                      line = i

    if line:
        print(line)
except FileNotFoundError:
    print('Cannot open file.')