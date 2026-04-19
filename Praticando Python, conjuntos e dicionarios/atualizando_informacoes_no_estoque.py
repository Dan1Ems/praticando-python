estoque = { 

    "Caderno universitário": 50, 

    "Caneta azul": 120, 

    "Borracha branca": 30 

} 

produto = input('Insira o nome do produto que deseja alterar: ')
quantidade = input('Digite a quantidade: ')

if produto in estoque: 
    estoque[produto] = quantidade 
    print("Quantidade atualizada com sucesso!") 
    print(estoque) 

else: 
    print("Produto não encontrado no estoque.") 