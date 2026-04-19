import re

texto = input('Digite o nome completo e o ano de nascimento do paciente: ')
padrao = r'(\w+) (\w+) - (\d{4})'

resultado = re.fullmatch(padrao, texto)

if resultado:
    nome1 = resultado.group(1)
    nome2 = resultado.group(2)
    ano = resultado.group(3)
    print(f'''
    Primeiro Nome: {nome1}
    Sobrenome: {nome2}
    Ano de Nascimento: {ano}
    ''')

else:
    print('Formato inválido!')