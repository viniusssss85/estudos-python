import sqlite3

conexao = sqlite3.connect("loja.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    estoque INTEGER NOT NULL
)
""")

cursor.execute("DELETE FROM produtos")
cursor.execute(
    "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
    ("Teclado", 150.0, 12)
)
cursor.execute(
    "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
    ("Mouse", 80.0, 5)
)
conexao.commit()

print("Produtos cadastrados:")
for linha in cursor.execute("SELECT id, nome, preco, estoque FROM produtos"):
    print(linha)

cursor.execute("UPDATE produtos SET estoque = estoque - 2 WHERE nome = ?", ("Teclado",))
conexao.commit()

print("\nDepois da venda de 2 teclados:")
for linha in cursor.execute("SELECT id, nome, preco, estoque FROM produtos WHERE estoque > 0"):
    print(linha)

print("\nProdutos acima de R$ 100:")
for linha in cursor.execute("SELECT nome, preco FROM produtos WHERE preco > ?", (100,)):
 print(linha) 
conexao.close()