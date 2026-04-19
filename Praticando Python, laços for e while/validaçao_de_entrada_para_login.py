while True:
    nome = input('Digite o nome de usuário: ')
    senha = input('Digite sua senha: ')

    if len(nome) < 5:
        print('Seu nome deve ter pelo menos 5 caracteres')
    elif len(senha) < 8:
        print('Sua senha deve ter pelo menos 8 caracteres')
    else:
        break

print('Cadastro realizado com sucesso!')