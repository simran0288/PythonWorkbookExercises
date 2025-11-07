pressure = float(input('Please enter the pressure in Pascals: '))
volume = float(input('Please enter the volume in liters: '))
temperature =  float(input('Please enter the temperature in degrees Kelvin: '))
r = 8.314
n = (pressure*volume)/(r*temperature)
print(f'The amount of gas in moles is {n} moles')