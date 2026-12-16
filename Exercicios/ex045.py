#LIBRARY
from random import choice
computer = choice(['Rock', 'Paper','Scissor'])
s_computer= 0
s_human= 0
print('JO-KEN-PÔ!!!')
print('1 = Rock')
print('2 = Paper')
print('3 = Scissor')
human = int(input('Make your choice: '))
#BLOCK 01
print('ROUND 01')
print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
if 'Rock' == computer :
    if 2 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 3 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 1 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
elif 'Paper' == computer:
    if 3 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 1 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 2 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
else :
    if 1 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 2 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 3 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
print(f'{computer}')
print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')

#BLOCK 02

computer = choice(['Rock', 'Paper','Scissor'])
print('JO-KEN-PÔ!!!')
print('1 = Rock')
print('2 = Paper')
print('3 = Scissor')
human = int(input('Make your choice: '))
print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
if 'Rock' == computer :
    if 2 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 3 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 1 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
elif 'Paper' == computer:
    if 3 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 1 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 2 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
else :
    if 1 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 2 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 3 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
print(f'{computer}')
print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')

#BLOCK 03

computer = choice(['Rock', 'Paper','Scissor'])
print('JO-KEN-PÔ!!!')
print('1 = Rock')
print('2 = Paper')
print('3 = Scissor')
human = int(input('Make your choice: '))
print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
if 'Rock' == computer :
    if 2 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 3 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 1 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
elif 'Paper' == computer:
    if 3 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 1 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 2 == human:
        print('DRAW!!')
    else :
        print('Invalid move')
else :
    if 1 == human:
        print('Human Wins!!!')
        s_human += 1
    elif 2 == human:
        print('Computer wins!!!')
        s_computer += 1
    elif 3 == human:
        print('DRAW!!')
    else :
        print('Invalid move')

if s_computer > s_human :
    print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
    print('!!!COMPUTER WINS!!!')
elif s_computer < s_human :
    print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
    print('!!!HUMAN WINS!!!')
else:
    print(f'HUMAN: {s_human} / COMPUTER: {s_computer}')
    print('!!!DRAW!!!')