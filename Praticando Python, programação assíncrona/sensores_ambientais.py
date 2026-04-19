import asyncio
import random

async def temperetura():
    while True:
        await asyncio.sleep(2)
        temp = random.randint(20, 30)
        print(f"[{2}s] Temperatura: {temp}°C")

async def umidade():
    while True:
        await asyncio.sleep(3)
        umidade = random.randint(50, 70)
        print(f"[{3}s] Umidade: {umidade}%")

async def qualidade():
    while True:
        await asyncio.sleep(5)
        qualidade = random.choice(["Boa", "Regular", "Ruim"])
        print(f"[{5}s] Qualidade: {qualidade}")

async def main():
    await asyncio.gather(temperetura(), umidade(), qualidade())

asyncio.run(main())