#LIBRARY
from datetime import date
#COLORS

#CODE
name = input('Enter your name: ')
year_of_birth = int(input('Enter your birth year: '))
current_year = date.today().year
verifying = current_year - year_of_birth
if verifying < 18:
    years_left = 18 - verifying
    print(f'Hello {name}, are you not yet at the required age to enter to join the army!!')
    print(f'There are still {years_left} years left until your enlistment')
elif verifying > 18:
    years_passed = verifying - 18
    print(f'Hello {name}, you have passed the time for military registration!')
    print(f'You are {years_passed} years past the registration deadline')
else:
    print(f'Hello {name}, are you ready to join the army!!! IS YOUR TIME SOLDIER!')