#CORES
cor = {'clean':'\033[m',
         'red':'\033[31m',
         'gree':'\033[32m',
         'blue':'\033[34m',
         'yellow':'\033[33m'}
#CODE0
nome = input('Digite o seu nome: ')
valorcasa = float(input('Quanto sera o valor da casa: '))
salario = float(input('Salario: '))
anos = int(input('Em quantos anos pretende terminar: '))
parcela = valorcasa / (anos * 12)
verify = salario * 0.30
if parcela <= verify:
    print(f'PARABENS!!!, sr(a) {nome}!!!')
    print(f'O seu emprestimo foi {cor['gree']}aprovado{cor['clean']} em {cor['blue']}{anos * 12}{cor['clean']}x de {cor['gree']}${parcela:.2f}{cor['clean']}')
else :
    print(f'Pedimos perdão sr(a) {nome}')
    print(f'Seu emprestimo foi {cor['red']}negado{cor['clean']} pois as parcelas {cor['red']}ultrapassaram{cor['clean']} 30% do seu salario')
    print(f'O valor da parcela ficou {cor['red']}${parcela:.2f}{cor['clean']} dividida em {anos * 12}. 30% do seu salario e exatamente: {cor['red']}${verify:.2f}{cor['clean']}.')
