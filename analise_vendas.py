import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random
from datetime import datetime, timedelta

# Configuração visual
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


# --- 1. GERANDO DADOS ---
def gerar_dados(n_linhas=1000):
    produtos = {
        'Notebook Gamer': {'preco': 4500, 'custo': 3200},
        'Mouse Sem Fio': {'preco': 150, 'custo': 50},
        'Monitor 24"': {'preco': 800, 'custo': 500},
        'Teclado Mecânico': {'preco': 350, 'custo': 200},
        'Smartphone X': {'preco': 2500, 'custo': 1800},
        'Fone Bluetooth': {'preco': 200, 'custo': 80}
    }
    regioes = ['Sudeste', 'Sul', 'Nordeste', 'Centro-Oeste', 'Norte']
    canais = ['Loja Física', 'Online']

    data_inicial = datetime(2023, 1, 1)
    dados = []

    for _ in range(n_linhas):
        prod_nome = random.choice(list(produtos.keys()))
        info = produtos[prod_nome]
        data = data_inicial + timedelta(days=random.randint(0, 365))
        qtd_base = random.randint(1, 3)
        if data.month in [11, 12]:
            qtd_base += random.randint(1, 3)

        dados.append({
            'Data': data,
            'Produto': prod_nome,
            'Categoria': 'Eletrônicos',
            'Regiao': random.choice(regioes),
            'Canal': random.choice(canais),
            'Preco_Unitario': info['preco'],
            'Custo_Unitario': info['custo'],
            'Quantidade': qtd_base
        })
    return pd.DataFrame(dados)


df = gerar_dados(2000)

# --- 2. TRATAMENTO ---
df['Faturamento'] = df['Preco_Unitario'] * df['Quantidade']
df['Lucro'] = (df['Preco_Unitario'] - df['Custo_Unitario']) * df['Quantidade']
df['Mes'] = df['Data'].dt.to_period('M').astype(str)

print("Análise concluída! Gerando gráficos...")

# --- 3. GERANDO E SALVANDO GRÁFICOS ---

# Gráfico 1: Linha do Tempo
vendas_mensais = df.groupby('Mes')['Faturamento'].sum().reset_index()
plt.figure(figsize=(14, 6))
sns.lineplot(data=vendas_mensais, x='Mes', y='Faturamento', marker='o', color='#2E86C1')
plt.title('Evolução do Faturamento Mensal', fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_faturamento.png')  # <--- ISSO SALVA A IMAGEM
print("Gráfico 1 salvo: grafico_faturamento.png")

# Gráfico 2: Barras de Lucro
lucro_produto = df.groupby('Produto')[['Lucro']].sum().sort_values('Lucro', ascending=False).reset_index()
plt.figure(figsize=(10, 6))
sns.barplot(data=lucro_produto, x='Lucro', y='Produto', palette='viridis')
plt.title('Ranking de Lucro por Produto', fontsize=14)
plt.tight_layout()
plt.savefig('grafico_produtos.png')  # <--- ISSO SALVA A IMAGEM
print("Gráfico 2 salvo: grafico_produtos.png")

# Gráfico 3: Heatmap
pivot_table = df.pivot_table(index='Regiao', columns='Canal', values='Faturamento', aggfunc='sum')
plt.figure(figsize=(8, 6))
sns.heatmap(pivot_table, annot=True, fmt='.0f', cmap='Blues')
plt.title('Calor de Vendas: Região x Canal', fontsize=14)
plt.tight_layout()
plt.savefig('grafico_heatmap.png')  # <--- ISSO SALVA A IMAGEM
print("Gráfico 3 salvo: grafico_heatmap.png")

print("\nSucesso! Verifique sua pasta. Os arquivos devem estar lá.")