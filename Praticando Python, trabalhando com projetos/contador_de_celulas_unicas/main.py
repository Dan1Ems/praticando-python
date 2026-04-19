from contador import contador

try:
    saque = int(input("Insira um valor de saque [divisível por 2]: "))
    contador(saque)
except ValueError:
    print("Insira um valor divisível por 2.")