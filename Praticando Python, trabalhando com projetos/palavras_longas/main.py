from verificacao import verificacao

texto = input("Insira um texto: ").strip()
if not texto:
    print(f"Erro: texto vazio.")
else:
    palavras = verificacao(texto)
    if palavras:
        for palavra, contagem in palavras.items():
            print(f"{palavra.title()}: {contagem}")
    else:
        print(f"Nenhuma palavra longa foi encontrada.")