a = int(input('Total de dias do projeto A: '))
b = int(input('Total de dias do projeto B: '))
c = int(input('Total de dias do projeto C: '))

if a < 0 or b < 0 or c < 0:
    print('Erro: os dias não podem ser negativos')
else:
    print(f'Tempo total: {a + b + c} dias')