import asyncio

pedidos = [
    {"id": 101, "pagamento_aprovado": True,  "estoque_disponivel": True},
    {"id": 102, "pagamento_aprovado": True,  "estoque_disponivel": False},
    {"id": 103, "pagamento_aprovado": False, "estoque_disponivel": True},
    {"id": 104, "pagamento_aprovado": True,  "estoque_disponivel": True},
    {"id": 105, "pagamento_aprovado": False, "estoque_disponivel": False},
]

async def verificar_pagamento(pedido):
    await asyncio.sleep(1)  # simula chamada a uma API de pagamento
    return pedido["pagamento_aprovado"]

async def verificar_estoque(pedido):
    await asyncio.sleep(1)  # simula consulta ao banco de dados
    return pedido["estoque_disponivel"]

async def processar_pedido(pedido):
    pid = pedido["id"]
    print(f"Processando pedido #{pid}...")

    if not await verificar_pagamento(pedido):
        print(f"Pedido #{pid} cancelado: pagamento recusado.\n")
        return

    if not await verificar_estoque(pedido):
        print(f"Pedido #{pid} cancelado: sem estoque.\n")
        return

    print(f"Pedido #{pid} confirmado! Enviado para entrega.\n")

async def main():
    tarefas = [asyncio.create_task(processar_pedido(pedido)) for pedido in pedidos]
    await asyncio.gather(*tarefas)
    print("Todos os pedidos foram processados!")

asyncio.run(main())