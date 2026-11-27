import pandas as pd


def analisar_dataframe(df):

    resultado = {}

    resultado["linhas"] = len(df)

    resultado["colunas"] = len(df.columns)

    resultado["duplicados"] = int(
        df.duplicated().sum()
    )

    resultado["nulos_por_coluna"] = (
        df.isnull().sum()
    )

    resultado["total_nulos"] = int(
        df.isnull().sum().sum()
    )

    percentual_duplicados = (
        resultado["duplicados"]
        / resultado["linhas"]
    ) * 100

    percentual_nulos = (
        resultado["total_nulos"]
        /
        (
            resultado["linhas"]
            * resultado["colunas"]
        )
    ) * 100

    score = (
        100
        - percentual_duplicados
        - percentual_nulos
    )

    if score < 0:
        score = 0

    resultado["score"] = round(score, 2)

    resultado["percentual_nulos"] = (
    (
        resultado["nulos_por_coluna"]
        / resultado["linhas"]
    ) * 100
).round(2)


    print(resultado)


    return resultado