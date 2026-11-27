import streamlit as st
import pandas as pd
import plotly.express as px

from analyzer import analisar_dataframe


st.set_page_config(
    page_title="BI Guardian",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ BI Guardian")

st.write(
    "Analisador de qualidade de dados para Power BI"
)

arquivo = st.file_uploader(
    "Selecione um CSV ou Excel",
    type=["csv", "xlsx"]
)

if arquivo:

    try:

        # Carregar arquivo
        if arquivo.name.endswith(".csv"):
            df = pd.read_csv(arquivo)
        else:
            df = pd.read_excel(arquivo)

        # Análise
        resultado = analisar_dataframe(df)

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
        # TABELA DE NULOS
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
            use_container_width=True
        )

        # =====================
        # GRÁFICO
        # =====================

        st.subheader("Gráfico de Nulos")

        grafico = px.bar(
            tabela_nulos,
            x="Coluna",
            y="Nulos",
            title="Quantidade de Nulos por Coluna",
            text="Nulos"
        )

        st.plotly_chart(
            grafico,
            use_container_width=True
        )

        # =====================
        # DIAGNÓSTICO
        # =====================

        st.subheader("Diagnóstico")

        for _, linha in tabela_nulos.iterrows():

            percentual = linha["% Nulos"]

            if percentual >= 70:
                st.error(
                    f"🚨 {linha['Coluna']} possui {percentual}% de valores nulos"
                )

            elif percentual >= 30:
                st.warning(
                    f"⚠️ {linha['Coluna']} possui {percentual}% de valores nulos"
                )

            else:
                st.success(
                    f"✅ {linha['Coluna']} possui {percentual}% de valores nulos"
                )

        # =====================
        # PREVIEW
        # =====================

        st.subheader("Preview da Base")

        st.dataframe(
            df.head(20),
            use_container_width=True
        )

    except Exception as erro:

        st.error(
            f"Erro: {erro}"
        )