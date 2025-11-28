# gerar_dados.py
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Carregar os dados existentes
try:
    df_clients = pd.read_csv("client.csv")
    df_vehicles = pd.read_csv("vehicle_0.csv")
    print("Arquivos originais carregados com sucesso.")
except FileNotFoundError:
    print("Erro: Certifique-se de que 'client.csv' e 'vehicle_0.csv' estão na pasta.")
    exit()

# 2. Configurações para gerar locações fictícias
num_locacoes = 1500  # Quantidade de aluguéis para gerar
locacoes = []

client_ids = df_clients['id'].tolist()
vehicle_ids = df_vehicles['id'].tolist()

# Preços base por categoria
precos = {
    'Compacto': 90, 'Econômico': 80, 'Sedan': 120, 'SUV': 150, 
    'Pick-up': 180, 'Utilitário': 160, 'Premium': 250, 'Elétrico': 200, 
    'Hatch': 85
}

start_date_range = datetime(2023, 1, 1)
end_date_range = datetime(2025, 12, 31)

def random_date(start, end):
    return start + timedelta(
        seconds=random.randint(0, int((end - start).total_seconds())))

print("Gerando histórico de locações...")

for i in range(num_locacoes):
    # Escolher cliente e veículo aleatórios
    c_id = random.choice(client_ids)
    v_id = random.choice(vehicle_ids)
    
    # Obter dados do veículo para calcular preço
    veh_data = df_vehicles[df_vehicles['id'] == v_id].iloc[0]
    cat = veh_data['categoria'] if 'categoria' in veh_data else 'Compacto'
    diaria = precos.get(cat, 100)
    
    # Datas
    dt_inicio = random_date(start_date_range, end_date_range)
    dias = random.randint(1, 15) # Aluguel de 1 a 15 dias
    dt_fim = dt_inicio + timedelta(days=dias)
    
    # Valor total (com leve variação aleatória)
    valor_total = (diaria * dias) + random.uniform(0, 50)
    
    locacoes.append({
        'id_locacao': i + 1000,
        'id_cliente': c_id,
        'id_veiculo': v_id,
        'data_inicio': dt_inicio.strftime("%Y-%m-%d"),
        'data_fim': dt_fim.strftime("%Y-%m-%d"),
        'valor_total': round(valor_total, 2),
        'status_pagamento': random.choice(['Pago', 'Pendente', 'Cancelado'])
    })

# 3. Salvar o novo arquivo
df_locacoes = pd.DataFrame(locacoes)
df_locacoes.to_csv("locacoes.csv", index=False)
print("Sucesso! Arquivo 'locacoes.csv' criado.")