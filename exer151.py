import sys  
length = len(sys.argv)
if length > 1:
 for i in range(1,length):
    try:
        file = open(sys.argv[i])
        for line in file:
          print(line, end='')
        file.close()
    except:
        print('Cannot open',sys.argv[i])
else:
    print('No file name entered.')
