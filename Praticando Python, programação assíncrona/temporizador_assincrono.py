import asyncio

async def temportizador():
    print('Temporizador iniciado...')
    await asyncio.sleep(3)
    print('Tempo finalizado após 3 segundos')

async def main():
    await temportizador()

asyncio.run(main())