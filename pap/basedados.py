import sqlite3

conn = sqlite3.connect("dados.db")
cursor = conn.cursor()

# tabela utilizadores
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# tabela reservas
cursor.execute("""
CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    produto TEXT,
    imagem TEXT,
    tempo_reserva INTEGER,
    concluida INTEGER DEFAULT 0
)
""")

# tabela favoritos
cursor.execute("""
CREATE TABLE IF NOT EXISTS favoritos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    produto TEXT,
    imagem TEXT
)
""")

conn.commit()
conn.close()

print("Base de dados criada com sucesso")