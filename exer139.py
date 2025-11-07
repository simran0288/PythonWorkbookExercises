def morse_code(message):
    message = message.upper()
    morse_diction = {'1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
                         'A':'.-','B':'-...','C':'-.-.',
                         'D':'-..','E':'.','F':'..-.',
                         'G':'--.','H':'....','I':'..',
                         'J':'.---','K':'-.-','L':'.-..',
                         'M':'--','N':'-.','O':'---',
                         'P':'.--.','Q':'--.-','R':'.-.',
                         'S':'...','T':'-','U':'..-','V':'...-',
                         'W':'.--','X':'-..-','Y':'-.--','Z':'--..','0':'-----'}
    output = ''
    for i in message:
        if i in morse_diction:
         output += morse_diction[i]+' '
    return output
message = input('Please enter your message: ')
print(morse_code(message))