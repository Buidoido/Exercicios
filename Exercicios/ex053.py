text = input('Enter a palindrome: ').upper().replace(' ','')
inverse = ''
for c in range(len(text)-1, -1, -1):
    inverse += text[c]
if inverse == text:
    print('Is palindrome')
else:
    print("I'm a stupid!!")