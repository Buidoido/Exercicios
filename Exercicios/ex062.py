num_1 = int(input('Enter an number: '))
num_2 = int(input('Enter an second number: '))
lc = 0
terms = 0
more_terms = 10
while more_terms != 0:
    terms += more_terms
    while lc != terms:
        lc += 1
        print(f'{num_1}', end='')
        print(f' -> ', end='')
        num_1 += num_2
    print('PAUSE')
    more_terms = int(input('How many additional terms: '))
print(f'Total terms: {lc}')