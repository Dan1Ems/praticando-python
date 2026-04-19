participantes = { 
    "Workshop 1": {"Alice", "Bruno", "Carla", "Diego"}, 
    "Workshop 2": {"Fernanda", "Gustavo", "Helena"} 
} 

remover = set(p.strip() for p in input('Nome do participante a ser removido: ').title().split(" "))
for ws in participantes.values():
    ws.difference_update(remover)

for ws, nomes in participantes.items(): 
    print(f"\n{ws}: {nomes}") 