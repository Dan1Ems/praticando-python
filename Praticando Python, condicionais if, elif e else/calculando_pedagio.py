distancia = float(input('Digitre a distância percorrida (km): '))

if distancia > 200:
    print('Pedagio: R$ 30,00')
elif 200 >= distancia > 100:
    print('Pedagio: R$ 20,00')
else:
    print('Pedagio: R$ 10,00')