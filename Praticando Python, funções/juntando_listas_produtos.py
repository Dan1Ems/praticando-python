produtos = (input('Digite o nome dos produtos: ').split(', '))
precos = input('Digite o preço dos produtos: ').split(', ')

for produto, preco in zip(produtos, precos):
    print(f'{produto}: R$ {preco}')