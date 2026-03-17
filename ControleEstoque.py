produtos = []

for i in range (1):
    nome = input("Digite o nome do Produto: ")
    quantidade = int(input("Digite sua quantidade: "))
    preco = float(input("Digite o Preço do produto: "))

    produto = {
    "nome" : nome,
    "quatidade" : quantidade,
    "preco" : preco     
}
    produtos.append(produto)

for produto in produtos:
    print(f" Nome do Produto: {produto['nome']}")
    print(f" Quatidade: {produto['quatidade']}")
    print(f" Preço: R${produto['preco']}")

if quantidade <= 5 :
    print(" Produto Abaixo do Estoque")
else:
    print("")
