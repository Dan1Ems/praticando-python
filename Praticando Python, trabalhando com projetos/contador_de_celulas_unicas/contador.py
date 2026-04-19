def contador(saque):
    cedulas = [100, 50, 20, 10, 5, 2]

    if saque <= 0:
        print("O valor deve ser positivo.")
    elif saque % 2 != 0:
        print("O valor deve ser divisível por 2.")
    else:
        print("Cédulas entregues: ")

        for cedula in cedulas:
            quantidade = saque // cedula
            if quantidade > 0:
                print(f"R$ {cedula}: {quantidade}")
                saque = saque % cedula
