import sys
if len(sys.argv) != 2:
    print('Invalid Entry')
else:
 try:
   file = open(sys.argv[1])
   list0 = file.readlines()
   for i in range(10):
    line = list0[(len(list0)-1)-i]
    if line != '':
     print(line)
   file.close()
 except FileNotFoundError:
    print('Entered file does not exist.')


