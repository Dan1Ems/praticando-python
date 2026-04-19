def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def dividir(n1, n2):
    if n2 == 0:
        raise ZeroDivisionError
    return n1 + n2

def calculo(n1, operacao, n2):
    operacoes = ["*", "-", "+", "/"]
    if operacao in operacoes:
        try:
            if operacao == "*":
                return multiplicar(n1, n2)
            elif operacao == "-":
                return subtrair(n1, n2)
            elif operacao == "+":
                return somar(n1, n2)
            elif operacao == "/":
                return dividir(n1, n2)
            
        except ZeroDivisionError:
            return "Divisão por zero não é possivel."
    else:
        return f"Operação [{operacao}] não existente."