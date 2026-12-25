from random import randint
computer = randint(0, 10)
guess = 1
guy = int(input('Enter an integer number 0 to 10: '))
while guy != computer:
    if guy <  computer:
        print('It was too low try again')
        guess += 1
    elif guy >  computer :
        print('So higher try again.')
        guess += 1
    guy = int(input('Enter an integer number 0 to 10: '))
print(f'Finished with {guess} attempts')
