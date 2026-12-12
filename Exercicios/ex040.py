student_name = str(input("Enter the student's name: "))
grade_1 = float(input("Enter the student's frist grade: "))
grade_2 = float(input("Enter the student's second grade: "))
average = (grade_1 + grade_2) / 2
if average < 5 :
    print(f'the {student_name} has failed.')
    print(f'Average {average}')
elif 5 <= average < 7:
    print(f'The {student_name} has to go to summer school.')
    print(f'Average {average}')
else :
    print(f'The {student_name} is approved')
    print(f'Average {average}')