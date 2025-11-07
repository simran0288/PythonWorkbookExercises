from exer117 import only_words
year = input('Please enter the year')
names = set()
boys = set()
try:
    year = int(year)
    filename_boys = f'{year}_BoysNames.txt'
    filename_girls = f'{year}_GirlsNames.txt'
    try:
        file_boys = open(filename_boys)
        file_girls = open(filename_girls)
        boys_text = file_boys.readline()
        girls_text = file_girls.readline()
        file_girls.close()
        file_boys.close()
        list_words_boys = only_words(boys_text)
        list_words_girls = only_words(girls_text)
        for i in range(0,len(list_words_boys)-1,2):
            boys.add(i)
        for j in boys:
            if j in list_words_girls:
                names.add(j)
        if names:
            print(f'Gender neutral names in {year} are: {names}')
        else:
            print(f'No gender neutral names found in the given year.')
    except FileNotFoundError:
        print('Data don\'t available for given year.' )

except ValueError:
    print('Please enter valid year.')

