lista1, lista2 = set(input('Primeira lista: ').lower().split(', ')), set(input('Segunda lista: ').lower().split(', '))
comuns = lista1.intersection(lista2)
sub_1 = lista1.difference(lista2)
sub_2 = lista2.difference(lista1)

print(f'''
    Produtos em comum: {', '.join(comuns)}
    Produtos da primeira lista: {', '.join(sub_1)}
    Produtos da segunda lista: {', '.join(sub_2)}
''')