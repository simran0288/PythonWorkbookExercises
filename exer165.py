from exer117 import only_words
start_year  = input('Please enter year where you want to start from: ')
end_year  = input('Please enter year where you want to end your analysis: ')
boys = {}
girls = {}
try:
    start_year = int(start_year)
    end_year = int(end_year)
    for year in range(start_year,end_year):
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
                    boys[list_words_boys[0]] = list_words_boys[1]
                    girls[list_words_girls[0]] = list_words_girls[1]
                    max_boys = max(boys.values())
                    max_girls = max(girls.values())
                    for i in boys:
                        if boys[i] == max_boys:
                            print(f'The famous boy\'s name from year {start_year} to {end_year} is {i}.')
                    for j in girls:
                        if girls[j] == max_girls:
                            print(f'The famous girl\'s name from year {start_year} to {end_year} is {j}.')
                except FileNotFoundError:
                    print('Cannot open file.')
except ValueError:
    print('Please enter valid year.')