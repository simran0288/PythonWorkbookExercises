while True:
 grade = input('Please enter a grade(Press enter to exit): ')
 grade = grade.upper()
 if grade in ['A+','A','A-','B+','B','B-','C+','C','C-','D+','D','F']:
    grade_point = ''
    if grade == 'A+' or grade == 'A':
        grade_point = 4.0
    elif grade == 'A-':
        grade_point = 3.7
    elif grade == 'B+':
        grade_point = 3.3
    elif grade == 'B':
        grade_point = 3.0
    elif grade == 'B-':
        grade_point = 2.7
    elif grade == 'C+':
        grade_point = 2.3
    elif grade == 'C':
        grade_point = 2.0
    elif grade == 'C-':
        grade_point = 1.7
    elif grade == 'D+':
        grade_point = 1.3
    elif grade == 'D':
        grade_point = 1.0
    elif grade == 'F':
        grade_point = 0
    if grade_point != '':
        print(f'The grade point for grade {grade} is {grade_point}.')
 else:
  try:
     grade_point = float(grade)
     grade = ''
     if grade_point > 4:
         grade = 'A+'
     elif grade_point == 4:
         grade = 'A'
     elif 3.7 <= grade_point < 4:
         grade = 'A-'
     elif 3.3 <= grade_point < 3.7:
         grade = 'B+'
     elif 3.0 <= grade_point < 3.3:
         grade = 'B'
     elif 2.7 <= grade_point < 3.0:
         grade = 'B-'
     elif 2.3 <= grade_point < 2.7:
         grade = 'C+'
     elif 2 <= grade_point < 2.3:
         grade = 'C'
     elif 1.7 <= grade_point < 2:
         grade = 'C-'
     elif 1.3 <= grade_point < 1.7:
         grade = 'D+'
     elif 1 <= grade_point < 1.3:
         grade = 'D'
     elif 0 <= grade_point < 1:
         grade = 'F'
     if grade:
         print(f'The grade for {grade_point} is {grade}.')
     else:
         print('Please enter valid grade.')
  except ValueError:
      print('Please enter valid grade.')
