text1, text2 = set(input('Primeiro texto: ').lower().split(' ')), set(input('Segundo texto: ').lower().split(' '))
uniao = text1.intersection(text2)
print(uniao)