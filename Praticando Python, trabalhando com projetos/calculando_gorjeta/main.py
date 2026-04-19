from gorjeta import valor_gorjeta, total_pagar

try:
    valor = float(input("Digite o valor da conta: "))
    gorjeta = float(input("Digite a porcentagem da gorjeta: "))

    print(f"Valor da gorjeta: R$ {valor_gorjeta(valor, gorjeta):.2f}")
    print(f"Total a pagar: R$ {total_pagar(valor, gorjeta):.2f}")

except ValueError:
    print("Erro: Digite um valor adequado.")