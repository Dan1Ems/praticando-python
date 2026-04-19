import random

def sortear():
    numero = random.randint(1, 100)
    return numero

def jogo():
    numero = sortear()
    tentativas = 1

    while True:
        try:
            jogada = int(input("Digite um número entre [1 - 100]: "))

            if not 1 <= jogada <= 100:
                raise ValueError
            
            if jogada == numero:
                return f"Você acertou o número em {tentativas} tentavias!"
            elif jogada < numero:
                print("Número muito baixo! Tente novamente!")
            else:
                print("Número muito alto! Tente novamente.")
            
            tentativas += 1

        except ValueError:
            print("Jogada inválida: Digite um número entre [1 - 100].")
    