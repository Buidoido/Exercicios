#LIBRARY
from datetime import date
#CODE
athlete_name = input(f'Enter the athlete name: ')
athlete_birth_year = int(input('Athlete birth year: '))
current_year = date.today().year
age = current_year - athlete_birth_year
if age <= 9: #17
    print(f"The athlete {athlete_name} have {age}, classified = Kids")
elif age <= 14:#12
    print(f"The athlete's {athlete_name} have {age}, classified = Children")
elif age <= 19:#7
    print(f"The athlete's {athlete_name} have {age}, classified = Junior")
elif age <= 25:#1
    print(f"The athlete's {athlete_name} have {age}, classified = Senior")
else :
    print(f"The athlete's {athlete_name} have {age}, classified = Master")