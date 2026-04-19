despensa = ['damasco']
item = input('Digite o item que quer verificar: ').lower()

if item in despensa:
    print(f'O item {item} está disponível')
else:
    print(f'O item {item} precisa ser comprado')