from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

produtos = [
    {"id": 1, "nome": "Teclado", "preco": 150.0, "estoque": 12},
    {"id": 2, "nome": "Mouse", "preco": 80.0, "estoque": 5},
]


class ProdutoNovo(BaseModel):
    nome: str
    preco: float
    estoque: int


@app.get("/")
def inicio():
    return {"mensagem": "API de produtos funcionando"}


@app.get("/produtos")
def listar_produtos():
    return produtos


@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    raise HTTPException(status_code=404, detail="Produto nao encontrado")


@app.post("/produtos")
def criar_produto(produto_novo: ProdutoNovo):
    novo_id = max(produto["id"] for produto in produtos) + 1
    produto = {
        "id": novo_id,
        "nome": produto_novo.nome,
        "preco": produto_novo.preco,
        "estoque": produto_novo.estoque,
    }
    produtos.append(produto)
    return produto