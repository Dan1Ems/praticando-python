def cupons(porcentagem):
    def desconto(preco):
        preco_desconto = preco - (preco * porcentagem / 100)
        return preco_desconto
    return desconto
    
porcentagem = float(input('Digite a porcentagem do desconto: '))
preco = float(input('Digite o valor da compra: '))

cupom = cupons(porcentagem)

print(f'O valor final é: {cupom(preco)}')