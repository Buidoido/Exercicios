addi = 0
total = 0
for c in range(1, 7):
    number = int(input('Enter an integer number: '))
    if number % 2==0:
        addi += number
        total += 1
print(f'The grand total was {addi} and the total number of even numbers {total}.')


