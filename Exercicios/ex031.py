distancia = float(input('Digite a quantidade de km: '))
if distancia <= 200:
    print(f'O total a pagar pela viagem é de {distancia * 0.50:.2f}R$.')
    print('Menor que 200km paga 0.50 por KM rodados.')
else:
    print(f'O total a pagar pela viagem é de {distancia * 0.45:.2f}R$.')
    print('Maior que 200km paga 0.45 por km rodados.')