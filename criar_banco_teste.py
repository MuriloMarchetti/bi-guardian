import sqlite3

conn = sqlite3.connect("bi_guardian_demo.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE clientes (
    id INTEGER,
    nome TEXT,
    email TEXT,
    cidade TEXT,
    valor REAL
)
""")

cursor.executemany(
    """
    INSERT INTO clientes
    VALUES (?, ?, ?, ?, ?)
    """,
    [
        (1, "Ana", "ana@email.com", "Curitiba", 1500),
        (2, "Carlos", "carlos@email.com", "São Paulo", 2500),
        (3, "João", None, None, 3200),
        (4, "Maria", "maria@email.com", "Rio", 1800)
    ]
)

conn.commit()
conn.close()

print("Banco criado!")