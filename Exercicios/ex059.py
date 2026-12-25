from time import sleep
num_1 = float(input('Enter an frist number: '))
num_2 = float(input('Enter an second number: '))
option = 0
while option != 5:
     print('[1] Addition.')
     print('[2] Multiplication.')
     print('[3] Bigger.')
     print('[4] New Numbers')
     print('[5] Exit')
     selection = int(input('Select the function: '))
     print('Verifying')
     sleep(1)
     if selection == 1:
          print('You selected addition')
          sleep(1)
          print(f'The sum of the numbers is {num_1:.0f} + {num_2:.0f} = {num_1 + num_2:.0f}')
     elif selection == 2:
          print('You selected Multiplication')
          sleep(1)
          print(f'The Multiplication of the numbers is {num_1:.0f} x {num_2:.0f} = {num_1 * num_2:.0f}')
     elif selection == 3:
          print('Checking for greater or similar')
          sleep(1)
          if num_1 > num_2:
               print(f'The number {num_1} bigger than {num_2}.')
          elif num_1 < num_2:
               print(f'The number {num_2} bigger than {num_1}.')
          else :
               print('Both numbers are equal')
     elif selection == 4:
          num_1 = float(input('Enter an frist number: '))
          num_2 = float(input('Enter an second number: '))
     elif selection == 5:
          option = 5
          sleep(1)
          print('Ending')
     else :
          print('Invalid number, try again!')
