question = int(input('Enter an integer number: '))
meter = 0
addi_1 = 0
while question != 999:
    meter += 1
    addi_1 += question
    question = int(input('Enter an integer number: '))
print(f'you entered {meter} numbers and the sum between them was {addi_1}.')
print('end')