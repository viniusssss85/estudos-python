import json

ARQUIVO = "produtos.json"


class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def mostrar(self):
        print(f"{self.nome} - R$ {self.preco:.2f} - estoque: {self.estoque}")

    def vender(self, quantidade):
        if quantidade > self.estoque:
            print("Estoque insuficiente.")
            return False
        self.estoque = self.estoque - quantidade
        print(f"Venda feita. Restam {self.estoque} unidades de {self.nome}.")
        return True

    def para_dicionario(self):
        return {
            "nome": self.nome,
            "preco": self.preco,
            "estoque": self.estoque
        }

    @staticmethod
    def de_dicionario(dados):
        return Produto(dados["nome"], dados["preco"], dados["estoque"])


def carregar():
    try:
        with open(ARQUIVO, "r") as arquivo:
            dados = json.load(arquivo)
        produtos = []
        for item in dados:
            produtos.append(Produto.de_dicionario(item))
        return produtos
    except FileNotFoundError:
        return []


def salvar(produtos):
    dados = []
    for produto in produtos:
        dados.append(produto.para_dicionario())
    with open(ARQUIVO, "w") as arquivo:
        json.dump(dados, arquivo, indent=2)


def listar(produtos):
    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return
    for numero, produto in enumerate(produtos, start=1):
        print(f"{numero} - ", end="")
        produto.mostrar()


def pedir_numero(produtos):
    try:
        numero = int(input("Numero do produto: "))
    except ValueError:
        print("Digite apenas numeros.")
        return None
    if numero < 1 or numero > len(produtos):
        print("Esse numero nao existe na lista.")
        return None
    return numero - 1


produtos = carregar()

while True:
    print("\n=== SISTEMA DE CADASTRO ===")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Vender produto")
    print("0 - Sair")

    try:
        opcao = int(input("Escolha uma opcao: "))
    except ValueError:
        print("Digite apenas numeros.")
        continue

    if opcao == 0:
        print("Ate logo!")
        break
    elif opcao == 1:
        nome = input("Nome do produto: ").strip()
        if nome == "":
            print("O nome nao pode ficar vazio.")
            continue
        try:
            preco = float(input("Preco: "))
            estoque = int(input("Estoque inicial: "))
        except ValueError:
            print("Preco e estoque precisam ser numeros.")
            continue
        produtos.append(Produto(nome, preco, estoque))
        salvar(produtos)
        print("Produto cadastrado!")
    elif opcao == 2:
        listar(produtos)
    elif opcao == 3:
        listar(produtos)
        indice = pedir_numero(produtos)
        if indice is not None:
            try:
                quantidade = int(input("Quantidade da venda: "))
            except ValueError:
                print("Digite apenas numeros.")
                continue
            if produtos[indice].vender(quantidade):
                salvar(produtos)
    else:
        print("Opcao invalida.")