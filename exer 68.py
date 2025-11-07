grade_point = 0
total = 0
grade = input('Please enter letter grade: ')
grade = grade.upper()
number = 0
while grade !='':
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
 else:
    print('Not a valid letter grade.')
 total += grade_point
 number += 1
 grade = input('Please enter letter grade (blank to quit): ')
average = total/number
print(f'The grade point is {average}.')