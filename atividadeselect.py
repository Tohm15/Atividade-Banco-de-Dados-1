import sqlite3

conn = sqlite3.connect("loja_select.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS venda")
cursor.execute("DROP TABLE IF EXISTS produto")
cursor.execute("DROP TABLE IF EXISTS cliente")

cursor.execute("""
CREATE TABLE cliente (
id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
cidade TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE produto (
id_produto INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
preco REAL NOT NULL,
estoque INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE venda (
id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
id_cliente INTEGER NOT NULL,
valor REAL NOT NULL,
data_venda TEXT NOT NULL,
FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
)
""")

clientes = [
("Ana Silva", "Macapá"),
("Bruno Costa", "Santana"),
("Carlos Almeida", "Macapá"),
("Mariana Souza", "Belém"),
("João Silva", "Santana"),
("Fernanda Lima", "Macapá"),
("Amanda Rocha", "Belém"),
("Pedro Martins", "Oiapoque"),
("Lucas Ferreira", "Macapá"),
("Aline Santos", "Santana")
]

cursor.executemany("""
INSERT INTO cliente (nome, cidade)
VALUES (?, ?)
""", clientes)

produtos = [
("Notebook Dell", 3500.00, 8),
("Mouse Gamer", 120.00, 25),
("Teclado Mecânico", 280.00, 15),
("Monitor 24 Polegadas", 900.00, 6),
("Cabo HDMI", 35.00, 50),
("Headset Bluetooth", 180.00, 12),
("Mousepad Grande", 45.00, 30),
("Memória RAM 8GB", 250.00, 10),
("SSD 480GB", 320.00, 4),
("Webcam Full HD", 210.00, 7),
("Microfone USB", 450.00, 3),
("Carregador Universal", 85.00, 18)
]

cursor.executemany("""
INSERT INTO produto (nome, preco, estoque)
VALUES (?, ?, ?)
""", produtos)

vendas = [
(1, 3500.00, "2026-05-01"),
(2, 120.00, "2026-05-02"),
(3, 900.00, "2026-05-03"),
(1, 280.00, "2026-05-04"),
(5, 35.00, "2026-05-05"),
(6, 180.00, "2026-05-06"),
(7, 320.00, "2026-05-07"),
(8, 450.00, "2026-05-08")
]

cursor.executemany("""
INSERT INTO venda (id_cliente, valor, data_venda)
VALUES (?, ?, ?)
""", vendas)

conn.commit()

consultas = [
"SELECT * FROM cliente;",
"SELECT * FROM produto;",
"SELECT nome, preco FROM produto;",
"SELECT * FROM produto WHERE preco > 100;",
"SELECT * FROM produto WHERE preco < 500;",
"SELECT * FROM cliente WHERE cidade = 'Macapá';",
"SELECT * FROM produto WHERE estoque > 10;",
"SELECT * FROM produto WHERE preco > 100 AND estoque > 5;",
"SELECT * FROM produto WHERE preco < 50 OR estoque > 20;",
"SELECT * FROM cliente WHERE nome LIKE 'A%';",
"SELECT * FROM produto WHERE nome LIKE '%note%';",
"SELECT * FROM produto WHERE preco BETWEEN 100 AND 500;",
"SELECT * FROM produto ORDER BY preco ASC;",
"SELECT * FROM produto ORDER BY preco DESC;",
"SELECT * FROM cliente ORDER BY nome ASC;",
"SELECT * FROM produto ORDER BY preco DESC, nome ASC;"
]

for i, query in enumerate(consultas, start=1):
    print(f"\nResultado da consulta {i}:")
    for row in cursor.execute(query):
        print(row)