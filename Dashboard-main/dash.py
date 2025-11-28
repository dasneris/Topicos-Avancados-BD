# dash.py
# Dashboard Otimizado para Locadora de Carros
# Requer: client.csv, vehicle_0.csv e locacoes.csv (gerado pelo script anterior)

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Locadora", layout="wide", page_icon="🚗")

# --- FUNÇÃO DE CARREGAMENTO INTELIGENTE ---
@st.cache_data
def load_data():
    # Tenta carregar os arquivos com tratamento de erro
    files = {
        "clientes": "client.csv",
        "veiculos": "vehicle_0.csv",
        "locacoes": "locacoes.csv" 
    }
    dfs = {}
    
    for key, file_path in files.items():
        try:
            # Tenta ler com utf-8 e separador virgula (padrão dos seus arquivos)
            df = pd.read_csv(file_path, on_bad_lines='skip')
            dfs[key] = df
        except FileNotFoundError:
            st.error(f"❌ Arquivo não encontrado: {file_path}. Rode o script 'gerar_dados.py' primeiro.")
            st.stop()
        except Exception as e:
            st.error(f"Erro ao ler {file_path}: {e}")
            st.stop()
    
    # Conversão de datas na tabela de locações
    if 'data_inicio' in dfs['locacoes'].columns:
        dfs['locacoes']['data_inicio'] = pd.to_datetime(dfs['locacoes']['data_inicio'])
    if 'data_fim' in dfs['locacoes'].columns:
        dfs['locacoes']['data_fim'] = pd.to_datetime(dfs['locacoes']['data_fim'])
        
    return dfs['clientes'], dfs['veiculos'], dfs['locacoes']

# --- CARREGAR DADOS ---
df_clients, df_vehicles, df_rentals = load_data()

# --- SIDEBAR (Filtros) ---
st.sidebar.title("🚗 Filtros Globais")

# Filtro de Data
min_date = df_rentals['data_inicio'].min().date()
max_date = df_rentals['data_inicio'].max().date()

start_date, end_date = st.sidebar.date_input(
    "Período de Locação",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Filtra o dataframe de locações
mask_date = (df_rentals['data_inicio'].dt.date >= start_date) & (df_rentals['data_inicio'].dt.date <= end_date)
df_rentals_filtered = df_rentals.loc[mask_date]

# --- MERGE DE DADOS (Cruzamento inteligente) ---
# Junta Locações com Veículos (para saber a categoria/modelo do carro alugado)
df_full = df_rentals_filtered.merge(df_vehicles, left_on='id_veiculo', right_on='id', how='left', suffixes=('', '_veh'))
# Junta com Clientes (para saber o nome de quem alugou)
df_full = df_full.merge(df_clients, left_on='id_cliente', right_on='id', how='left', suffixes=('', '_cli'))

# --- PÁGINA PRINCIPAL ---
st.title("📊 Dashboard Executivo - Locadora")
st.markdown("---")

# KPIs (Indicadores Principais)
col1, col2, col3, col4 = st.columns(4)

receita_total = df_rentals_filtered['valor_total'].sum()
ticket_medio = df_rentals_filtered['valor_total'].mean()
total_locacoes = df_rentals_filtered.shape[0]
carros_ativos = df_vehicles[df_vehicles['ativo'] == True].shape[0]

col1.metric("Receita no Período", f"R$ {receita_total:,.2f}")
col2.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
col3.metric("Total de Locações", total_locacoes)
col4.metric("Frota Ativa", carros_ativos)

st.markdown("---")

# --- GRÁFICOS ---
tab1, tab2, tab3 = st.tabs(["📈 Análise de Receita", "🚘 Análise de Frota", "📋 Dados Detalhados"])

with tab1:
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        st.subheader("Faturamento por Categoria de Veículo")
        if 'categoria' in df_full.columns:
            fig_cat = px.bar(df_full.groupby('categoria')['valor_total'].sum().reset_index(), 
                             x='categoria', y='valor_total', text_auto='.2s', 
                             color='categoria', title="Receita por Categoria")
            st.plotly_chart(fig_cat, use_container_width=True)
        else:
            st.warning("Coluna 'categoria' não encontrada.")

    with col_g2:
        st.subheader("Faturamento Mensal")
        # Criar coluna Mês-Ano
        df_full['mes_ano'] = df_full['data_inicio'].dt.to_period('M').astype(str)
        receita_mes = df_full.groupby('mes_ano')['valor_total'].sum().reset_index()
        fig_line = px.line(receita_mes, x='mes_ano', y='valor_total', markers=True, title="Evolução da Receita")
        st.plotly_chart(fig_line, use_container_width=True)

with tab2:
    col_f1, col_f2 = st.columns(2)
    
    with col_f1:
        st.subheader("Status da Frota Atual")
        status_counts = df_vehicles['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Quantidade']
        fig_pie = px.pie(status_counts, values='Quantidade', names='Status', hole=0.4)
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col_f2:
        st.subheader("Top 10 Modelos Mais Alugados")
        if 'modelo' in df_full.columns:
            top_modelos = df_full['modelo'].value_counts().head(10).reset_index()
            top_modelos.columns = ['Modelo', 'Locações']
            fig_bar_h = px.bar(top_modelos, x='Locações', y='Modelo', orientation='h', color='Locações')
            st.plotly_chart(fig_bar_h, use_container_width=True)

with tab3:
    st.subheader("Últimas Locações")
    # Selecionar colunas amigáveis para exibir
    cols_show = ['id_locacao', 'data_inicio', 'data_fim', 'nome', 'modelo', 'placa', 'valor_total']
    # Filtrar apenas as colunas que existem
    cols_exists = [c for c in cols_show if c in df_full.columns]
    
    st.dataframe(
        df_full[cols_exists].sort_values('data_inicio', ascending=False),
        use_container_width=True,
        hide_index=True
    )