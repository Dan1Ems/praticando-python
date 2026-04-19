def conversor(arr):
    return (int(numero) for numero in arr)

def verificacao(arr):
    for num in arr:
        if not isinstance(num, int):
            return 'Conversão fracassada'
        return 'Conversão realizada com exito'

telefones = ["11987654321", "21912345678", "31987654321", "11911223344"]

print(verificacao(conversor(telefones)))