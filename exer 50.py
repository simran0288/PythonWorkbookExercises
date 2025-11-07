magnitude = float(input('Please enter the magnitude of earthquake: '))
descriptor = ''
if magnitude <2:
    descriptor = 'micro'
elif 2<=magnitude <3:
    descriptor = 'very minor'
elif 3<=magnitude <4:
    descriptor = 'minor'
elif 4<=magnitude <5:
    descriptor = 'light'
elif 5<=magnitude <6:
    descriptor = 'moderate'
elif 6<=magnitude <7:
    descriptor = 'strong '
elif 7<=magnitude <8:
    descriptor = 'major'
elif 8<=magnitude <10:
    descriptor = 'great'
elif 10<magnitude:
    descriptor = 'meteoric'
if descriptor:
    print(f'A magnitude {magnitude} earthquake is considered to be a {descriptor} earthquake.')