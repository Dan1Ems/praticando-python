numeros = input('Digite os números: ').split(' ')
numero_pares = filter(lambda x: int(x) % 2 == 0, numeros)

print(f'Numeros pares:', " ".join(numero_pares))