salario = float(input('Digite o seu salario: '))
if salario > 1250.00:
    print(f'O aumento salarial será de 10% total: {(salario*0.10)+salario:.2f}R$')
else :
    print(f'O aumento salarial será de 15% total: {(salario*0.15)+salario:.2f}R$')
