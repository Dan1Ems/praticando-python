import re

titulo = input('Digite o título do livro: ')
letra = input('Digite a letra inicial para pesquisa: ')
palavras = re.findall(rf'\b{letra}[a-zà-ÿ]*', titulo, re.IGNORECASE)
print(palavras)