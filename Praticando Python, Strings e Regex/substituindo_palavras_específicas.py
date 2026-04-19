import re

texto = input('Digite o texto a ser revisado: ')
palavra_velha = input('Insira a palavra a ser substituida: ')
palavra_nova = input('Insira a palavra nova: ')
texto_novo = texto.replace(palavra_velha, palavra_nova)

print(texto_novo)