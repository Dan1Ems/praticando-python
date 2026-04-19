nomes = ['Ana', 'Carlos', 'Pedro']

nome_antigo = input('Digite o nome a ser substituido: ')
nome_novo = input('Digite o nome novo: ')

if nome_antigo in nomes:
    for i, nome in enumerate(nomes):
        if nome == nome_antigo:
            nomes.pop(i)
            nomes.insert(i, nome_novo)

    print(nomes)
else:
    print('Nome não encontrado')