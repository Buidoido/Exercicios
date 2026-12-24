average_age = 0
old_man_name = ''
old_man_age = 0
how_m_women20 = 0
for a in range(1, 5):
    name = str(input('Enter a name: ')).strip().upper()
    age = int(input('Enter an age: '))
    gender = str(input('Enter a gender "M" or "F": ')).strip().upper()
    average_age +=age
    if a == 1 and gender == 'M':
        old_man_name = name
        old_man_age = age
    elif gender == 'M' and age > old_man_age:
        old_man_age = age
        old_man_name = name
    if gender == 'F' and age < 20:
        how_m_women20 += 1
print(f'Average age = {average_age/4}')
print(f'Old man name = {old_man_name}')
print(f"How many woman are under 20 years old = {how_m_women20}")