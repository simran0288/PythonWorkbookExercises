wavelength = float(input('Please enter the wavelength in nm: '))
violet = 380<=wavelength<450
blue = 450<=wavelength<495
green = 495<=wavelength<570
yellow = 570<=wavelength<590
orange = 590<=wavelength<620
red = 620<=wavelength<750
color = ''
if violet:
    color = 'violet'
elif blue:
    color = 'blue'
elif green:
    color = 'green'
elif yellow:
    color = 'yellow'
elif orange:
    color = 'orange'
elif red:
    color = 'red'
if color:
 print(f'The wavelength {wavelength} nm has a {color} color.')
else:
 print('The entered wavelength is outside of the visible spectrum.')