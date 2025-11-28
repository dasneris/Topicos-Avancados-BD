# Dashboard de Gestão - Locadora de Veículos

Este projeto consiste em um dashboard interativo desenvolvido em Python (Streamlit) para a análise de dados de uma locadora de veículos. O sistema processa dados de clientes e frota para apresentar indicadores financeiros e operacionais estratégicos.

## Funcionalidades

* **Visão Geral (KPIs):** Receita total, ticket médio, volume de locações e contagem de frota ativa.
* **Gráficos Interativos (Plotly):**
    * Receita por Categoria (SUV, Sedan, Econômico, etc.).
    * Evolução temporal do faturamento (Linha do tempo).
    * Status da frota (Pizza).
    * Ranking de modelos mais alugados.
* **Tratamento de Dados:** Script dedicado (`gerar_dados.py`) para corrigir inconsistências na base original e gerar histórico de locações realista.
* **Documentação:** Script para geração automática de documentação técnica em PDF.

## Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Interface:** [Streamlit](https://streamlit.io/)
* **Análise de Dados:** [Pandas](https://pandas.pydata.org/)
* **Visualização:** [Plotly Express](https://plotly.com/python/)
* **Relatórios:** [FPDF](https://pyfpdf.readthedocs.io/)

## Estrutura do Projeto

| Arquivo | Função |
| :--- | :--- |
| `dash.py` | **Aplicação Principal.** Código do dashboard em Streamlit. |
| `gerar_dados.py` | **Script ETL.** Cruza `client.csv` e `vehicle_0.csv` para gerar `locacoes.csv`. |
| `gerar_doc.py` | **Documentação.** Gera um PDF explicando o projeto. |
| `client.csv` | Base de dados original de clientes. |
| `vehicle_0.csv` | Base de dados original de veículos. |
| `locacoes.csv` | Arquivo de transações gerado automaticamente. |

##  Como Executar o Projeto

Siga a ordem abaixo para garantir que os dados estejam corretos antes de abrir o visualizador.

1. Instalar Dependências
Abra seu terminal e instale as bibliotecas necessárias:

pip install streamlit pandas plotly fpdf

2. Preparar os Dados (Obrigatório na primeira vez)
Execute este script para gerar a base de dados corrigida (locacoes.csv):

python gerar_dados.py


3. Executar o Dashboard
Inicie a aplicação web:

streamlit run dash.py

O dashboard abrirá automaticamente no seu navegador padrão.

4. Gerar Documentação em PDF (Opcional)
Se desejar um arquivo PDF com o resumo técnico do projeto:

python gerar_doc.py

Observação: Certifique-se de que os arquivos client.csv e vehicle_0.csv estejam na mesma pasta dos scripts Python.