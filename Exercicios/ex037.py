#COLORS
color = {'red':'\033[1;31m',
         'gree':'\033[1;32m',
         'yellow':'\033[1;33m',
         'clean':'\033[m'}
#CODE
name = input('Enter your name: ').strip().capitalize()
number = int(input(f'Hello, {name} enter an integer value: '))
conversion = input(f'{name}, what is the conversion, bin, oct, hexa? ').strip().lower()
if 'bin' in conversion:
    print(f'The number in {color['red']}binary{color['clean']} is : {color['red']}{bin(number)[2:]}{color['clean']}')
elif 'oct' in conversion:
    print(f'The number in {color['gree']}octal{color['clean']} is : {color['gree']}{oct(number)[2:]}{color['clean']}')
elif 'hexa' in conversion:
    print(f'The number in {color['yellow']}hexadecimal{color['clean']} is : {color['yellow']}{hex(number)[2:]}{color['clean']}')
else:
    print('Error!')