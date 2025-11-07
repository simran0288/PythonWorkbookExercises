message = input(f'Please enter the message: ')
shift = int(input(f'Please enter the shift value: '))
new_message = ''

for alphabet in message:
    a = ord(alphabet)
    if 'A' <= alphabet <= 'Z':  # For uppercase letters
        code = (a - 65 + shift) % 26 + 65
        new_message += chr(code)
    elif 'a' <= alphabet <= 'z':  # For lowercase letters
        code = (a - 97 + shift) % 26 + 97
        new_message += chr(code)
    else:
        new_message += chr(a)
print(new_message, end="")


