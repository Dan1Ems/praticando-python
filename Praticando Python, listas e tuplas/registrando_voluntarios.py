voluntarios = []

print('Digite [sair] para sair')
while True:
    voluntario = input('digite o nome do voluntário: ')
    if voluntario == 'sair':
        break;
    voluntarios.append(voluntario)

print(f'Voluntários registrados: {voluntarios}')
