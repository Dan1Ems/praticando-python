import time

tarefas = []

def adicionar_tarefa():
    tarefa = input("Digite o nome da tarefa que deseja adicionar: ")
    if tarefa in tarefas:
        print(f"A tarefa {tarefa} já está na lista.")
        gerenciador_tarefas()
    tarefas.append(tarefa)
    print(f"Tarefa [{tarefa}] adicionada")
    time.sleep(1)
    gerenciador_tarefas()

def listar_tarefas():
    for i,tarefa in enumerate(tarefas):
        print(f"{i + 1}. {tarefa}")
    
    time.sleep(2)
    gerenciador_tarefas()

def remover_tarefa():
    try:
        tarefa = int(input("Digite o número da tarefa que deseja remover: "))
        if len(tarefas) != 0:
            tarefas.pop(tarefa - 1)
            print(f"Tarefa {tarefa} removida!")
        else:
            print("Nenhuma tarefa para remover.")

        time.sleep(1)
        gerenciador_tarefas()

    except  ValueError:
        print("Erro: entrada inválida. Digite um número.")
        time.sleep(1)
        remover_tarefa()

def gerenciador_tarefas():
    print("""
        1. Adicionar tarefa
        2. Listar tarefas
        3. Remover tarefa
        4. Encerrar programa
    """)

    while True:
        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                adicionar_tarefa()
            elif opcao == 2:
                listar_tarefas()
            elif opcao == 3:
                remover_tarefa()
            elif opcao == 4:
                encerrar_programa()
                break
            else:
                raise ValueError
        
        except ValueError:
            print("Erro: escolha uma opção entre [1 - 4]")
            time.sleep(1)

def encerrar_programa():
    print("Encerrando programa...")