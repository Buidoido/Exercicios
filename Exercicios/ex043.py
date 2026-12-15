weight = float(input('Enter your weight: '))
height =  float(input('Enter your height: '))
bmi = weight / (height ** 2)
if bmi < 18.5 :
    print(f'Your BMI is {bmi:.2f} you are underweight.')
elif bmi < 25 :
    print(f'Your BMI is {bmi:.2f}, you are ideal weight.')
elif bmi < 30:
    print(f'Your BMI is {bmi:.2f}, you are overweight.')
elif bmi < 40:
    print(f'Your BMI is {bmi:.2f}, you are obesity.')
else:
    print(f'Your BMI is {bmi:.2f}, you are morbid obesity.')