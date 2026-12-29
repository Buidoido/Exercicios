num_1 = int(input('Enter an integer number: '))
num_fs_1 = 0
num_fs_2 = 1
meter = 3
print(f'{num_fs_1}'' -> 'f'{num_fs_2}', end =' -> ')
while meter <= num_1 :
    meter +=1
    num_fs_3 = num_fs_1 + num_fs_2
    print(f'{num_fs_3}', end='')
    print(f' -> ', end='')
    num_fs_1 = num_fs_2
    num_fs_2 = num_fs_3
print('END')