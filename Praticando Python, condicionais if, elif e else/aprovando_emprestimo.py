renda = float(input('digite a valor da sua renda mensal: '))
emprestimo = float(input('Digite o valor do empréstimo: '))

if emprestimo <= renda * 30 / 100 and renda > 2000:
    print('Empréstimo permitido')
elif renda <=2000:
    print('Empréstimo negado: renda insuficiente')
else:
    print('Empréstimo negado: emprestimo maior que 30% da renda')