#LIBRARY
from time import sleep
#Analisando triangulo v3.0
line_1 = float(input('Enter a first line: '))
line_2 = float(input('Enter a second line: '))
line_3 = float(input('Enter a third line: '))
print('Verifying!!')
sleep(2)
if line_1 + line_2 > line_3 and line_2 + line_3 > line_1 and line_3 + line_1 > line_2 :
    print('The sum of the lines forms a triangle.')
    print('Checking Format!!!')
    sleep(1)
    if line_1 == line_2 == line_3:
        print('Its Forms An equilateral triangle.')
    elif line_1 == line_2 != line_3 or line_1 == line_3 != line_2 or line_3 == line_2 != line_1:
        print('Its Forms An Isosceles triangle.')
    else:
        print('Its Forms An Scalene triangle.')
else :
    print('They do not form a triangle.')
