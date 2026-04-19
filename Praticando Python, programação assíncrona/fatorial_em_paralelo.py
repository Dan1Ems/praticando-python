import asyncio
import math

numeros = [5, 3, 7, 4, 6, 100]

async def factorial(n):
    if n <= 10:
        await asyncio.sleep(n)
    else:
        await asyncio.sleep(11)

    print(f'Fatorial de {n}: {math.factorial(n)}')

async def main():
    tarefas = [asyncio.create_task(factorial(n)) for n  in numeros]
    await asyncio.gather(*tarefas)

asyncio.run(main())