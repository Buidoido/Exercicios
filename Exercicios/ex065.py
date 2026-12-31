meter = 0
accumulator = 0
ask = 'Y'
highest_v = 0
lowest_v = 0
average_v = 0
while ask == 'Y':
    question = int(input('Enter an integer number: '))
    meter += 1
    accumulator += question
    if meter == 1:
        highest_v = question
        lowest_v = question
    else:
        if highest_v < question:
            highest_v = question
        elif lowest_v > question :
            lowest_v = question
    ask = str(input('You need a new number :[Y] or [N]')).strip().upper()[0]
    average_v = accumulator / meter
print(f'Average Value = {average_v:.0f}')
print(f'Highest Value = {highest_v}')
print(f'lowest Value = {lowest_v}')
print('END')

