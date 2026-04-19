import random

def limpar_texto(texto):
    texto = texto.lower()
    characters = """,.!|?;:\|"'[]}{()"""
    for char in characters:
        texto.replace(char, "")
    return texto

def jogo(jogada):
    jogada = limpar_texto(jogada)
    jogada = jogada.title()

    jogadas = ["Pedra", "Papel", "Tesoura"]
    jogada_computador = random.choice(jogadas)

    print(f"O computador escolheu: {jogada_computador}")

    if jogada not in jogadas:
        return "Faça uma jogada válida."

    if jogada_computador == jogada:
        return "Empate!"
    elif (
        (jogada_computador == "Pedra" and jogada == "Tesoura") or 
        (jogada_computador == "Tesoura" and jogada == "Papel") or 
        (jogada_computador == "Papel" and jogada == "Pedra")
    ):
        return "Você perdeu!"
    else:
        return "Você venceu!"