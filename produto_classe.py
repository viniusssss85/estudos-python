class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def mostrar(self):
        print(f"Produto: {self.nome}")
        print(f"Preco: R$ {self.preco:.2f}")
        print(f"Em estoque: {self.estoque} unidades")

    def vender(self, quantidade):
        if quantidade > self.estoque:
            print("Estoque insuficiente.")
        else:
            self.estoque = self.estoque - quantidade
            print(f"Venda feita. Restam {self.estoque} unidades.")

    def repor(self, quantidade):
        self.estoque = self.estoque + quantidade
        print(f"Reposicao feita. Agora sao {self.estoque} unidades.")


teclado = Produto("Teclado", 150.0, 12)
mouse = Produto("Mouse", 80.0, 5)

teclado.mostrar()
teclado.vender(2)
teclado.mostrar()
mouse.mostrar()
mouse.vender(10)
mouse.repor(20)
mouse.mostrar()