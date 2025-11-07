grade_point = float(input('Please enter grade point: '))
grade = ''
if grade_point>4:
    grade = 'A+'
elif grade_point== 4:
    grade = 'A'
elif 3.7<=grade_point<4:
    grade = 'A-'
elif 3.3<=grade_point<3.7:
    grade = 'B+'
elif 3.0<=grade_point<3.3:
    grade = 'B'
elif 2.7<=grade_point<3.0:
    grade = 'B-'
elif 2.3<=grade_point<2.7:
    grade = 'C+'
elif 2<=grade_point<2.3:
    grade = 'C'
elif 1.7<=grade_point<2:
    grade = 'C-'
elif 1.3<=grade_point<1.7:
    grade = 'D+'
elif 1<=grade_point<1.3 :
    grade = 'D'
elif 0<=grade_point<1:
    grade = 'F'
if grade:
    print(f'The grade for {grade_point} is {grade}.')
