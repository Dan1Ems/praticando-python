notas = input("Digite as notas dos alunos: ").split(", ")
notas = [float(nota) for nota in notas]
media = sum(notas) / len(notas)

print(f"Média final da turma: {media:.2f}")