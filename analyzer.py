import pandas as pd


def analisar_colunas(df):

    perfil = []

    for coluna in df.columns:

        nulos = int(df[coluna].isnull().sum())

        percentual_nulos = round(
            (nulos / len(df)) * 100,
            2
        )

        unicos = int(
            df[coluna].nunique()
        )

        percentual_unicos = round(
    (unicos / len(df)) * 100,
    2
)
        eh_chave = percentual_unicos >= 90

        tipo = str(
            df[coluna].dtype
        )

        if percentual_nulos >= 70:
            categoria = "Crítica"

        elif eh_chave:
            categoria = "Possível Chave"

        elif "int" in tipo or "float" in tipo:
         categoria = "Possível Medida"

        elif unicos <= 20:
            categoria = "Possível Dimensão"

        else:
            categoria = "Normal"

        perfil.append({
            "Coluna": coluna,
            "Tipo": tipo,
            "Nulos": nulos,
            "% Nulos": percentual_nulos,
            "Valores Únicos": unicos,
            "% Únicos": percentual_unicos,
            "Chave": eh_chave,
            "Categoria": categoria
        })

    return pd.DataFrame(perfil)


def analisar_dataframe(df):

    power_query_sugestoes = []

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

    resultado["score"] = round(
        score,
        2
    )

    resultado["percentual_nulos"] = (
        (
            resultado["nulos_por_coluna"]
            / resultado["linhas"]
        ) * 100
    ).round(2)

    resultado["perfil_colunas"] = (
        analisar_colunas(df)
    )

    resultado["sugestoes"] = gerar_sugestoes(
        resultado
    )

    # =====================
    # POWER QUERY ADVISOR
    # =====================

    if resultado["duplicados"] > 0:

        power_query_sugestoes.append(
"""
Table.Distinct(
    Fonte
)
"""
        )

    for coluna, percentual in resultado[
        "percentual_nulos"
    ].items():

        if percentual >= 70:

            power_query_sugestoes.append(
f"""
Table.RemoveColumns(
    Fonte,
    {{"{coluna}"}}
)
"""
            )

        elif percentual >= 20:

            power_query_sugestoes.append(
f"""
Table.SelectRows(
    Fonte,
    each [{coluna}] <> null
)
"""
            )

    resultado[
        "power_query_sugestoes"
    ] = power_query_sugestoes

    return resultado

def gerar_sugestoes(resultado):
    
    

    sugestoes = []


    perfil = resultado["perfil_colunas"]

    for _, linha in perfil.iterrows():

        coluna = linha["Coluna"]

        categoria = linha["Categoria"]

        if categoria == "Crítica":

            sugestoes.append(
                f"🚨 A coluna '{coluna}' possui muitos nulos. Avalie remover ou corrigir a origem."
            )

        elif categoria == "Possível Chave":

            sugestoes.append(
                f"🔑 A coluna '{coluna}' pode ser utilizada como chave de relacionamento."
            )

        elif categoria == "Possível Dimensão":

            sugestoes.append(
                f"📚 A coluna '{coluna}' pode ser utilizada em filtros e segmentações."
            )

        elif categoria == "Possível Medida":

            sugestoes.append(
                f"📊 A coluna '{coluna}' pode ser utilizada em métricas e agregações."
            )

    return sugestoes