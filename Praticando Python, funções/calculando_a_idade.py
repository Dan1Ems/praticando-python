def idade(ano_nascimento, ano_atual):
    if ano_atual - ano_nascimento <= 0:
        return 'Inválido'
    return f'Você tem {ano_atual - ano_nascimento} anos'

nascimento = int(input('Digite seu ano de nascimento: '))
atual = int(input('Digite o ano atual: '))

print(idade(nascimento, atual))
