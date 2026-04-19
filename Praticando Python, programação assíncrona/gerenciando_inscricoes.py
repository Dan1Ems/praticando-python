import asyncio

cursos = {
    "Python Avançado": {"vagas": 2, "inscritos": []},
    "Java para Iniciantes": {"vagas": 1, "inscritos": []},
    "Machine Learning": {"vagas": 0, "inscritos": []},
}
 
alunos = [
    {"nome": "Alice", "curso": "Python Avançado"},
    {"nome": "Bruno", "curso": "Python Avançado"},
    {"nome": "Carlos", "curso": "Java para Iniciantes"},
    {"nome": "Daniela", "curso": "Machine Learning"},
    {"nome": "Alice", "curso": "Python Avançado"},  # Tentativa de inscrição duplicada
]

async def vagas(aluno, curso):
    for nome, status in cursos.items():
        if nome == curso:
            if status['vagas'] > 0 and aluno not in status['inscritos']:
                status['inscritos'].append(aluno)
                status['vagas'] -= 1
                return True
            
            elif status['vagas'] > 0 and aluno in status['inscritos']:
                return "Inscrito"
            
            else:
                return False

async def incricao(aluno, curso):
    await asyncio.sleep(1)
    print(f"Inscrevendo {aluno} no curso {curso}...")

    resultado = await vagas(aluno, curso)

    if resultado:
        print(f"Incrição aceita: {aluno} no curso {curso}\n")
    elif resultado == "Inscrito":
        print(f"Incrição cancelada: {aluno} já está na turma.\n")
    else:
        print(f"Incrição cancelada: turma lotada.\n")

async def main():
    tarefas = [asyncio.create_task(incricao(aluno['nome'], aluno['curso'])) for aluno in alunos]
    await asyncio.gather(*tarefas)

    print("Todas as incrições foram processadas!")

asyncio.run(main())