num_1 = int(input('Enter an number: '))
num_2 = int(input('Enter an second number: '))
lc = 0
while lc != 10:
    lc += 1
    print(f'{num_1}', end ='')
    print(f' -> ', end = '')
    num_1 += num_2
print(' END ')