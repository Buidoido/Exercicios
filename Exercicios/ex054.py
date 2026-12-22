from datetime import date
current_year = date.today().year
majority = 0
underage = 0
for c in range(1, 7 + 1):
    birth_year = int(input('Enter your year of birth: '))
    if current_year - birth_year >= 21:
        majority += 1
    else:
        underage += 1
print(f'Adults = {majority}')
print(f'Under age = {underage}')