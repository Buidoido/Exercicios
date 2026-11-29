n1 = float(input('Digite o Primeiro Nnumero: '))
n2 = float(input('Digite o Segundo Numero: '))
n3 = float(input('Digite o Segundo Numero: '))
maior = n1
#bloco 01 maior
if n2 > maior:
    maior = n2
if n3 > maior:
    maior = n3
#bloco 02 menor
menor = n1
if n2 < menor:
    menor = n2
if n3 < menor:
    menor = n3
#Exibição Dos Ganhadores
print(f'O numero maior e {maior}.')
print(f'O numero menor e {menor}.')
