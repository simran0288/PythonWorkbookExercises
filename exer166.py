from exer117 import only_words
boys = set()
girls = set()
try:
    for year in range(1900, 2013):
        filename_boys = f'{year}_BoysNames.txt'
        filename_girls = f'{year}_GirlsNames.txt'
        file_boys = open(filename_boys)
        file_girls = open(filename_girls)
        boys_text = file_boys.read()
        girls_text = file_girls.read()
        file_girls.close()
        file_boys.close()
        list_words_boys = only_words(boys_text)
        list_words_girls = only_words(girls_text)
        for i in range(0,len(list_words_boys)-1,2):
            boys.add(list_words_boys[i])
        for j in range(0,len(list_words_girls)-1,2):
            girls.add(list_words_girls[j])
    print(f'Every distinct name used for boy from year 1900 to 2000 is:  {boys}')
    print(f'Every distinct name used for girl from year 1900 to 2000 is: {girls}')
except FileNotFoundError:
        print('Cannot open file.')