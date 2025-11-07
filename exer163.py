from exer117 import only_words
boys = set()
girls = set()
for year in range(1900,2013):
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
        girls.add(list_words_girls[0])
        boys.add(list_words_boys[0])


    except FileNotFoundError:
        print('Cannot open file.')
print(f'Most popular names for boys are: '
      f'{boys}')
print(f'Most common names for girls are:'
      f'{girls}')
