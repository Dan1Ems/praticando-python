participantes = { 
    "Mariana": 25, 
    "Carlos": 32, 
    "Beatriz": 28, 
    "Rafael": 35 
} 

print(f"Nomes: {', '.join(participantes.keys())}")
print(f"Idades: {', '.join(str(idade) for idade in participantes.values())}")

print('Participantes: ')
for nome, idade in participantes.items():
    print(f'- {nome.ljust(8)}: {idade} anos')