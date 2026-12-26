#FACTORIAL C   ALCULATION
num_1 = int(input('Enter an number: '))
c = num_1
fact = 1
while c > 0:
    print(f'{c}',end ='')
    print(f' x 'if c > 1 else ' = ', end ='')
    fact *= c
    c -= 1
print(f'{fact}')
