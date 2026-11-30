from db_connector import conectar_sqlite

df = conectar_sqlite(
    "bi_guardian_demo.db",
    "SELECT * FROM clientes"
)

print(df)
