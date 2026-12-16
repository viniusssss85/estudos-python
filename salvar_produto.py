import json

produto = {
    "nome": "Teclado",
    "preco": 150.0,
    "estoque": 12
}

with open("produto.json", "w") as arquivo:
    json.dump(produto, arquivo)

print("Produto salvo em produto.json")

with open("produto.json", "r") as arquivo:
    produto_lido = json.load(arquivo)

print(f"Produto lido: {produto_lido['nome']}")
print(f"Preco lido: R$ {produto_lido['preco']:.2f}")
print(f"Estoque lido: {produto_lido['estoque']} unidades")