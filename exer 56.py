frequency = float(input('Please enter the frequency of electromagnetic radiation in Hz: '))
name = ''
if frequency<(3*10**9):
    name = 'Radio Waves'
elif (3*10**9)<=frequency<(3*10**12):
    name = 'Microwaves'
elif (3*10**12)<=frequency<(4.3*10**14):
    name = 'Infrared Light'
elif (4.3*10**14)<=frequency<(7.5*10**14):
    name = 'Visible Light'
elif (7.5*10**14)<=frequency<(3*10**17):
    name = 'Ultraviolet Light'
elif (3*10**17)<=frequency<(3*10**19):
    name = 'X-Rays'
elif (3*10**19)<=frequency:
    name = 'Gamma Rays'
if name:
    print(f'{frequency:.2f} Hz corresponds to frequency of {name}.')
