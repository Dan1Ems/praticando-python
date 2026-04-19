permissoes = set(['leitura', 'escrita', 'execução', 'compartilhamento'])

print(f'Permissões principais: {', '.join(permissoes)}')
solicitacao = set(p.strip() for p in input("Permissões solicitadas: ").lower().split(','))

if solicitacao.issubset(permissoes):
    print('As permissões solicitadas fazem parte das permissões principais.')
else:
    print('As permissões solicitadas não fazem parte das permissões principais.')