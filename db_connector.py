import pandas as pd

from sqlalchemy import create_engine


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