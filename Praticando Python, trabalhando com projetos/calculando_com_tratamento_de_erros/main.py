from calculo import calculo

try:
    n1 = float(input("Digite um número: "))
    operacao = input("Digite a operação [+, -, /, *]: ")
    n2 = float(input("Digite mais um número: "))
    print(calculo(n1, operacao, n2))

except ValueError:
    print("Erro: entrada inválida. Digite um número.")