def limpar_texto(texto):
    texto = texto.lower()
    return texto

def contagem(texto):
    texto = limpar_texto(texto)

    if not texto.strip():
        return "Erro: Nenhuma palavra válida foi encontrada."
    
    contador = 0
    vogais = "aeiou"
    for letra in texto:
        if letra in vogais: 
            contador += 1
    
    return f"A frase tem {contador} vogais"
