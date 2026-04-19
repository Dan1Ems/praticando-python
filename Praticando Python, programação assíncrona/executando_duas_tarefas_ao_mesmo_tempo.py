import asyncio

async def corrotina(tarefa):
    print(f'Iniciando {tarefa}...')
    await asyncio.sleep(3)
    print(f'{tarefa} concluída.')

async def main():
    tarefa1 = asyncio.create_task(corrotina('Análise de dados'))
    tarefa2 = asyncio.create_task(corrotina('Tratamento de dados'))

    await asyncio.gather(tarefa1, tarefa2)

asyncio.run(main())