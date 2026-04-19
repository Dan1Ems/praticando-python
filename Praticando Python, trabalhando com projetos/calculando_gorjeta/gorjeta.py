def valor_gorjeta(valor, gorjeta):
    return valor * gorjeta / 100

def total_pagar(valor, gorjeta):
    preco_gorjeta = valor_gorjeta(valor, gorjeta)
    total = valor + preco_gorjeta
    return total
