def saudacao(hora):
    if hora < 12:
        return 'Bom dia'
    elif 12 >= hora < 18:
        return 'Boa tarde'
    else:
        return 'Boa noite'
    
hora = float(input('Digite o horário atual: '))

print(saudacao(hora))