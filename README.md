##🛡️ BI Guardian

Ferramenta de Data Profiling, Data Quality e Power Query Advisor para Power BI.

O BI Guardian foi desenvolvido para acelerar a análise de qualidade de dados antes da construção de modelos analíticos e dashboards no Power BI.

A ferramenta permite analisar arquivos locais ou tabelas diretamente em bancos de dados relacionais, identificando problemas de qualidade e gerando sugestões automáticas em Power Query (M).

🚀 Funcionalidades
📁 Arquivos
Upload de arquivos CSV
Upload de arquivos Excel (.xlsx)
🗄️ Banco de Dados
Conexão com PostgreSQL
Conexão com MySQL
Teste de conexão
Listagem automática de tabelas
Análise direta de tabelas do banco
📊 Data Profiling

Análise automática de:

Quantidade de linhas
Quantidade de colunas
Valores nulos
Registros duplicados
Percentual de preenchimento
Qualidade geral da base
🎯 Classificação Automática de Colunas

Detecção de:

🔑 Possível Chave
📚 Possível Dimensão
📊 Possível Medida
🚨 Coluna Crítica
⚠️ Diagnóstico Automático

Identificação de:

Colunas com excesso de nulos
Problemas de modelagem
Campos candidatos a relacionamento
Possíveis medidas para agregação
⚡ Power Query Advisor

Geração automática de sugestões em linguagem M (Power Query)

Exemplos:

Power Query
Table.Distinct(
Fonte
)
Power Query
Table.SelectRows(
Fonte,
each [COLUNA] <> null
)
Power Query
Table.RemoveColumns(
Fonte,
{"COLUNA"}
)
🏗️ Estrutura do Projeto
Plain Text
bi_guardian/
 
├── app.py
├── analyzer.py
├── db_connector.py
├── criar_banco_teste.py
├── teste_sqlite.py
├── requirements.txt
├── .gitignore
└── README.md
app.py

Responsável por:

Interface Streamlit
Upload de arquivos
Integração com bancos
Exibição dos dashboards
Power Query Advisor
analyzer.py

Responsável por:

Data Profiling
Score de qualidade
Diagnóstico automático
Geração de sugestões
Geração de Power Query
db_connector.py

Responsável por:

PostgreSQL
MySQL
SQLite (testes)
Teste de conexão
Listagem de tabelas
Execução de consultas
📈 Fluxo da Aplicação
Plain Text
CSV / Excel / Banco
↓
DataFrame
↓
Data Profiling
↓
Quality Score
↓
Diagnóstico
↓
Power BI Advisor
↓
Geração Power Query
🛠️ Tecnologias Utilizadas
Python
Streamlit
Pandas
Plotly
SQLAlchemy
PostgreSQL
MySQL
SQLite
PyMySQL
Psycopg2
⚙️ Instalação

Clone o projeto:

Shell
git clone https://github.com/MuriloMarchetti/bi-guardian.git

Entre na pasta:

Shell
cd bi-guardian
 

Crie o ambiente virtual:

Shell
python -m venv .venv
 

Ative o ambiente:

Windows
Shell
.venv\Scripts\activate

Instale as dependências:

Shell
pip install -r requirements.txt

Execute:

Shell
streamlit run app.py
📷 Demonstração
Dashboard de Qualidade
Métricas principais
Score de qualidade
Nulos por coluna
Diagnóstico automático
Integração com Banco de Dados
MySQL
PostgreSQL
Listagem de tabelas
Análise direta da origem
Power Query Advisor

Geração de código Power Query baseada nos problemas identificados na análise.

🎯 Casos de Uso
Análise exploratória de dados
Auditoria de qualidade
Preparação para Power BI
Engenharia de dados
Governança de dados
Validação de datasets
🔮 Roadmap
✅ Versão 1.0
CSV
Excel
PostgreSQL
MySQL
SQLite para testes
Data Profiling
Data Quality Score
Diagnóstico automático
Power Query Advisor
🚧 Versão 2.0
Exportação PDF
Exportação Excel
Detecção de CPF
Detecção de CNPJ
Detecção de E-mail
Detecção de Datas
Dashboard Executivo
Script M consolidado
👨‍💻 Autor

Murilo Luiz Marchetti

GitHub:

Plain Text
https://github.com/MuriloMarchetti
📄 Licença

Projeto desenvolvido para fins de estudo, portfólio e demonstração técnica.

Nenhum dado corporativo é armazenado ou distribuído neste repositório.

Eu ainda adicionaria no topo três imagens:

Dashboard principal
Conexão MySQL/PostgreSQL
Power Query Advisor