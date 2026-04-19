def soma(n):
    if n <= 0:
        return 0
    return n + soma(n - 1)

numero = int(input('Digite um número positivo: '))
operacao = soma(numero)

print(f'O soma total é: {operacao}')