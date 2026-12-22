num = int(input('Enter an number: '))
hmt = 0
for c in range(1, num + 1):
    if num % c == 0 :
        hmt += 1
if hmt == 2:
    print('It is a prime number')
else:
    print('It is not a prime number')
