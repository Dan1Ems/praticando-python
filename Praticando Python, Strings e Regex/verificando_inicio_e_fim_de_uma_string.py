url = input('Insira a URL: ')

if url.startswith('https://') and url.endswith('.com'):
    print('URL válida!')
else:
    print('URL inválida')