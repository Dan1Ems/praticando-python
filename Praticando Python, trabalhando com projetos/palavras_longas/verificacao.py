def limpar_texto(texto):
    texto = texto.lower()
    characters = """,.!|?;:\|"'[]}{()"""
    for char in characters:
        texto.replace(char, "")
    return texto


def verificacao(texto):
    if not texto.strip():
        return {}
    texto = limpar_texto(texto)
    palavras = texto.split()
    dict = {}
    for palavra in palavras:
        if len(palavra) > 10:
            dict[palavra] = dict.get(palavra, 0) + 1
    
    return dict
