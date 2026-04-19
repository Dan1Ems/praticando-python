convidados = set()

print('Digite [sair] para encerrar o programa')
while True:
    convidado = input('Insira o nome do convidado: ')
    if convidado.lower() == 'sair':
        break
    convidados.add(convidado)

print(', '.join(convidados))