import sys
if len(sys.argv) < 2:
    print('Invalid Entry')
else:
 try:
   file = open(sys.argv[1])
   for i in range(10):
    line = file.readline().rstrip()
    if line != '':
     print(line)
   file.close()
 except FileNotFoundError:
    print('Entered file does not exist.')


