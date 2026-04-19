equipe_a = set(p.strip() for p in input('Tarefas da equipe A: ').lower().split(','))
equipe_b = set(p.strip() for p in input('Tarefas da equipe B: ').lower().split(','))
uniao = equipe_a.union(equipe_b)

tirar = set(p.strip() for p in input('Digite as tarefas que deseja remover: ').lower().split(','))
tarefas_finais = uniao.difference(tirar)

print(f'Tarefas finais: {', '.join(tarefas_finais)}')

# A: planejar reunião, revisar documento, testar sistema
# B: testar sistema, implementar funcionalidade, corrigir bug