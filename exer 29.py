temperature = float(input('Please enter the temperature in degrees Celsius: '))
wind_speed = float(input("Please enter the wind speed in kilometers per hour: "))
WCI = 13.12 + (0.6215*temperature)-(11.37*(wind_speed**0.16)) + ((0.3965*temperature)*(wind_speed**0.16))
print(f'Wind chill index is {round(WCI)}')