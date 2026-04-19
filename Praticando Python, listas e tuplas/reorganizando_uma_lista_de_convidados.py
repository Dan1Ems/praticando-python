convidados = ['Ana', 'Pedro', 'João']

print(f'Lista atual de convidados: {convidados}')
nome = input('Digite o nome para adicionar: ')
posicao = int(input('Digite a posição que quer adicionar: '))

convidados.insert(posicao - 1, nome)
print(convidados)