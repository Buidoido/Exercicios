#Analisando triangulo v1.0
n1 = float(input('Digite a primeira reta: '))
n2 = float(input('Digite a Segunda reta: '))
n3 = float(input('Digite a terceira reta: '))
if n1 + n2 > n3 and n2 + n3 > n1 and n3 + n1 > n2:
    print('Os valores formam um triangulo')
else :
    print('Os valores não formam um triangulo')
