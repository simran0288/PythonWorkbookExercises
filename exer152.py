def numbered_lines(input_file,output_file):
 try:
    file = open(input_file)
    lines_list = file.readlines()
    file.close()
    numbered_list = []
    length = len(lines_list)
    for i in range(length):
        numbered_list.append(f'{i+1}: {lines_list[i].rstrip()}')
    new_file = open(output_file,'w')
    for j in range(length):
        new_file.write(numbered_list[j]+'\n')
    new_file.close()
    read_mode = open(output_file)
    for numbered_line in read_mode:
     print( numbered_line,end='')
    return ''
 except FileNotFoundError:
     return f'Cannot open/display {input_file}'
def main():
    input_file = input('Please enter the name of file.')
    output_file = input('Please enter the new name of file in which you want to keep numbered lines.')
    output = numbered_lines(input_file,output_file)
    print(output)
if __name__ == '__main__':
    main()