from db_connector import conectar_postgres


df = conectar_postgres(
    usuario="seu_usuario",
    senha="sua_senha",
    host="172.16.xxx.xxx",
    porta="5432",
    banco="nome_banco",
    sql="SELECT 1"
)

print(df.head())
