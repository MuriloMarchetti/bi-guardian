import pandas as pd

from sqlalchemy import create_engine


def conectar_sqlite(
    arquivo_banco,
    sql
):

    engine = create_engine(
        f"sqlite:///{arquivo_banco}"
    )

    return pd.read_sql(
        sql,
        engine
    )

def listar_tabelas_postgres(
    usuario,
    senha,
    host,
    porta,
    banco
):

    engine = create_engine(
        f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    query = """
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    """

    return pd.read_sql(
        query,
        engine
    )


def testar_conexao_postgres(
    usuario,
    senha,
    host,
    porta,
    banco
):

    engine = create_engine(
        f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    conn = engine.connect()

    conn.close()

    return True

def testar_conexao_mysql(
    usuario,
    senha,
    host,
    porta,
    banco
):

    engine = create_engine(
        f"mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    conn = engine.connect()

    conn.close()

    return True


def conectar_postgres(
    usuario,
    senha,
    host,
    porta,
    banco,
    sql
):

    engine = create_engine(
        f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    return pd.read_sql(
        sql,
        engine
    )


def conectar_mysql(
    usuario,
    senha,
    host,
    porta,
    banco,
    sql
):

    engine = create_engine(
        f"mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    return pd.read_sql(
        sql,
        engine
    )

def listar_tabelas_mysql(
    usuario,
    senha,
    host,
    porta,
    banco
):

    engine = create_engine(
        f"mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    query = """
    SHOW TABLES
    """

    return pd.read_sql(
        query,
        engine
    )
