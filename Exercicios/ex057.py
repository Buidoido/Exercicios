gender = str(input('Enter the gender : [W/M] ')).strip().upper()
while gender != 'M' and gender != 'W':
    print('Enter The gender again')
    gender = str(input('Enter the gender : [W/M] ')).strip().upper()
print(f'The gender {gender} is registered successfully.')