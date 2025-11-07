def is_integer(s):
    removed_space_string = s.strip(' ')
    if len(removed_space_string)>=1:
        integer = True
    else:
        integer = False
    if (removed_space_string[0] in ['+','-'] and len(removed_space_string)>=2) or (removed_space_string[0] in ['0','1','2','3','4','5','6','7','8','9']):
        integer = True
        for i in removed_space_string[1:len(removed_space_string)]:
          if i in ['0','1','2','3','4','5','6','7','8','9']:
              integer = True
          else:
              integer = False
              break
    else:
        integer = False
    return integer
def main():
    s = input('Please enter a string: ')
    output = is_integer(s)
    if output:
        print('The entered string represents an integer.')
    else:
        print('The entered string does not represent an integer.')
if __name__ == '__main__':
    main()