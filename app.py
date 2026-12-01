import streamlit as st
import pandas as pd
import plotly.express as px
from db_connector import (
    conectar_postgres,
    conectar_mysql,
    listar_tabelas_postgres,
    listar_tabelas_mysql,
    testar_conexao_postgres,
    testar_conexao_mysql
)

from analyzer import analisar_dataframe


def exibir_dashboard(df, resultado):

    # =====================
    # MÉTRICAS
    # =====================

    st.subheader("Métricas")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "Linhas",
            resultado["linhas"]
        )

    with col2:
        st.metric(
            "Colunas",
            resultado["colunas"]
        )

    with col3:
        st.metric(
            "Duplicados",
            resultado["duplicados"]
        )

    with col4:
        st.metric(
            "Nulos",
            resultado["total_nulos"]
        )

    with col5:
        st.metric(
            "Score",
            f"{resultado['score']}%"
        )

    # =====================
    # NULOS POR COLUNA
    # =====================

    st.subheader("Nulos por Coluna")

    tabela_nulos = pd.DataFrame({
        "Coluna": resultado["nulos_por_coluna"].index,
        "Nulos": resultado["nulos_por_coluna"].values,
        "% Nulos": resultado["percentual_nulos"].values
    })

    tabela_nulos = tabela_nulos.sort_values(
        by="Nulos",
        ascending=False
    )

    st.dataframe(
        tabela_nulos,
        width="stretch"
    )

    # =====================
    # GRÁFICO
    # =====================

    st.subheader("Gráfico de Nulos")

    grafico = px.bar(
        tabela_nulos,
        x="Coluna",
        y="Nulos",
        text="Nulos",
        title="Quantidade de Nulos por Coluna"
    )

    st.plotly_chart(
        grafico,
        width="stretch"
    )

    # =====================
    # PERFIL DAS COLUNAS
    # =====================

    st.subheader(
        "Perfil das Colunas"
    )

    st.dataframe(
        resultado["perfil_colunas"],
        width="stretch"
    )

    # =====================
    # DIAGNÓSTICO
    # =====================

    st.subheader(
        "Diagnóstico"
    )

    for _, linha in resultado[
        "perfil_colunas"
    ].iterrows():

        categoria = linha["Categoria"]

        if categoria == "Crítica":

            st.error(
                f"🚨 {linha['Coluna']} possui {linha['% Nulos']}% de nulos"
            )

        elif categoria == "Possível Chave":

            st.success(
                f"🔑 {linha['Coluna']} pode ser uma chave"
            )

        elif categoria == "Possível Dimensão":

            st.info(
                f"📚 {linha['Coluna']} pode ser uma dimensão"
            )

        elif categoria == "Possível Medida":

            st.success(
                f"📊 {linha['Coluna']} pode ser uma medida"
            )

    # =====================
    # POWER BI ADVISOR
    # =====================

    st.subheader(
        "Power BI Advisor"
    )

    for sugestao in resultado["sugestoes"]:

        st.info(
        sugestao
    )
        st.subheader(
    "⚡ Power Query Gerado"
)

    for codigo in resultado[
    "power_query_sugestoes"
]:

        st.code(
        codigo
    )

    st.subheader(
    "Power Query Advisor"
)

    for codigo in resultado[
    "power_query_sugestoes"
]:

     st.code(
        codigo,
        language="sql"
    )

    # =====================
    # PREVIEW
    # =====================

    st.subheader(
        "Preview da Base"
    )

    st.dataframe(
        df.head(20),
        width="stretch"
    )


# =====================
# CONFIGURAÇÃO
# =====================

st.set_page_config(
    page_title="BI Guardian",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ BI Guardian")

st.write(
    "Analisador de qualidade de dados para Power BI"
)

if "lista_tabelas" not in st.session_state:
    st.session_state.lista_tabelas = []

# =====================
# ABAS
# =====================

tab1, tab2 = st.tabs(
    [
        "📁 Arquivo",
        "🗄️ Banco de Dados"
    ]
)

# =====================
# ABA ARQUIVO
# =====================

with tab1:

    arquivo = st.file_uploader(
        "Selecione um CSV ou Excel",
        type=["csv", "xlsx"]
    )

    if arquivo:

        try:

            if arquivo.name.endswith(".csv"):

                df = pd.read_csv(
                    arquivo
                )

            else:

                df = pd.read_excel(
                    arquivo
                )

            resultado = analisar_dataframe(
                df
            )

            exibir_dashboard(
                df,
                resultado
            )

        except Exception as e:

            st.error(
                f"Erro ao processar arquivo: {e}"
            )

# =====================
# ABA BANCO DE DADOS
# =====================

with tab2:

    st.subheader(
        "Conexão com Banco de Dados"
    )

    tipo_banco = st.selectbox(
        "Banco",
        [
            "PostgreSQL",
            "MySQL"
        ]
    )

    host = st.text_input(
        "Host",
        value="localhost"
    )

    porta = st.text_input(
        "Porta",
        value="5555" if tipo_banco == "PostgreSQL" else "5555"
    )

    banco = st.text_input(
        "Banco"
    )

    usuario = st.text_input(
        "Usuário"
    )

    senha = st.text_input(
        "Senha",
        type="password"
    )

    # =====================
    # TESTAR CONEXÃO
    # =====================

    if st.button(
        "✅ Testar Conexão"
    ):

        try:

            if tipo_banco == "PostgreSQL":

                testar_conexao_postgres(
                    usuario,
                    senha,
                    host,
                    porta,
                    banco
                )

            else:

                testar_conexao_mysql(
                    usuario,
                    senha,
                    host,
                    porta,
                    banco
                )

            st.success(
                "Conexão realizada com sucesso!"
            )

        except Exception as e:

            st.error(
                f"Erro de conexão: {e}"
            )

    # =====================
    # LISTAR TABELAS
    # =====================

    if st.button(
        "📋 Listar Tabelas"
    ):

        try:

            if tipo_banco == "PostgreSQL":

                tabelas = listar_tabelas_postgres(
                    usuario,
                    senha,
                    host,
                    porta,
                    banco
                )

                lista_tabelas = tabelas[
                    "table_name"
                ].tolist()

            else:

                tabelas = listar_tabelas_mysql(
                    usuario,
                    senha,
                    host,
                    porta,
                    banco
                )

                lista_tabelas = tabelas.iloc[
                    :,
                    0
                ].tolist()

            st.session_state.lista_tabelas = (
                lista_tabelas
            )

            st.success(
                "Tabelas carregadas com sucesso"
            )

        except Exception as e:

            st.error(
                f"Erro ao listar tabelas: {e}"
            )

    # =====================
    # ESCOLHER TABELA
    # =====================

    if st.session_state.lista_tabelas:

        tabela_escolhida = st.selectbox(
            "Escolha uma tabela",
            st.session_state.lista_tabelas
        )

        if st.button(
            "🔍 Analisar Tabela"
        ):

            try:

                sql = f"""
                SELECT *
                FROM {tabela_escolhida}
                LIMIT 10
                """

                if tipo_banco == "PostgreSQL":

                    df = conectar_postgres(
                        usuario,
                        senha,
                        host,
                        porta,
                        banco,
                        sql
                    )

                else:

                    df = conectar_mysql(
                        usuario,
                        senha,
                        host,
                        porta,
                        banco,
                        sql
                    )

                resultado = analisar_dataframe(
                    df
                )

                exibir_dashboard(
                    df,
                    resultado
                )

            except Exception as e:

                st.error(
                    f"Erro ao analisar tabela: {e}"
                )