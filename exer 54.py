rating = float(input('Please enter your rating: '))
meaning = ''
if rating == 0.0:
    meaning = 'Unacceptable'
elif rating == 0.4:
    meaning = 'Acceptable'
elif rating >= 0.6:
    meaning = 'Meritorious'
else:
    print('Entered rating is invalid.')
if meaning:
    salary_raise = rating * 2400
    print(f'Your performance was {meaning}.')
    print(f'You will receive a raise of ${salary_raise:.2f}.')

