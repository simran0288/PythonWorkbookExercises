month = input('Please enter your month of birth: ')
day = int(input('Please enter your day of birth: '))
Zodiac_sign = ''
if month == 'December':
    if day >= 22:
        Zodiac_sign = 'Capricorn'
    else:
        Zodiac_sign = 'Sagittarius'
elif month == 'January':
    if day >= 20 :
        Zodiac_sign = 'Aquarius'
    else:
        Zodiac_sign = 'Capricorn'
elif month == 'February':
    if day >= 19:
        Zodiac_sign = 'Pisces'
    else:
        Zodiac_sign = 'Aquarius'
elif month == 'March':
        if day >= 21:
            Zodiac_sign = 'Aries'
        else:
            Zodiac_sign = 'Pisces'
elif month == 'April':
    if day >= 20:
        Zodiac_sign = 'Taurus'
    else:
        Zodiac_sign = 'Aries'
elif month == 'May':
    if day >= 21:
        Zodiac_sign = 'Gemini'
    else:
        Zodiac_sign = 'Taurus'
elif month == 'June':
    if day >= 21:
        Zodiac_sign = 'Cancer'
    else:
        Zodiac_sign = 'Gemini'
elif month == 'July':
    if day >= 23 :
        Zodiac_sign = 'Leo'
    else:
        Zodiac_sign = 'Cancer'
elif month == 'August':
    if day >= 23:
        Zodiac_sign = 'Virgo'
    else:
        Zodiac_sign = 'Leo'
elif month == 'September':
    if day >= 23 :
        Zodiac_sign = 'Libra'
    else:
        Zodiac_sign = 'Virgo'
elif month == 'October':
    if day >= 23:
        Zodiac_sign = 'Scorpio'
    else:
        Zodiac_sign = 'Libra'
elif month == 'November':
    if day >= 22 :
        Zodiac_sign = 'Sagittarius'
    else:
        Zodiac_sign = 'Scorpio'
if Zodiac_sign:
    print(f'Your Zodiac sign is {Zodiac_sign}.')