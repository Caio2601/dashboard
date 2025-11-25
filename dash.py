import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============================================================
#   1. DADOS
# ============================================================
df_importancia = pd.DataFrame({
    'Fator': ['Eficiência (IPK)', 'Infraestrutura (Terminal)', 'Distância (Custo)'],
    'Peso (%)': [45, 35, 20]
})

dados_bairros = [
    {'Bairro': 'Meireles', 'Distancia': 3, 'Renda': 12500, 'Status': 'Mantido'},
    {'Bairro': 'Aldeota', 'Distancia': 4, 'Renda': 9800, 'Status': 'Mantido'},
    {'Bairro': 'Papicu', 'Distancia': 6, 'Renda': 4200, 'Status': 'Mantido'},
    {'Bairro': 'Benfica', 'Distancia': 3.5, 'Renda': 3100, 'Status': 'Mantido'},
    {'Bairro': 'Barra do Ceará', 'Distancia': 9, 'Renda': 980, 'Status': 'Risco'},
    {'Bairro': 'Granja Portugal', 'Distancia': 12, 'Renda': 750, 'Status': 'Cortado'},
    {'Bairro': 'Bom Jardim', 'Distancia': 13, 'Renda': 815, 'Status': 'Cortado'},
    {'Bairro': 'Genibaú', 'Distancia': 14, 'Renda': 784, 'Status': 'Cortado'},
    {'Bairro': 'Mondubim', 'Distancia': 15, 'Renda': 1400, 'Status': 'Cortado'},
    {'Bairro': 'Jangurussu', 'Distancia': 16, 'Renda': 1200, 'Status': 'Cortado'},
    {'Bairro': 'Aracapé', 'Distancia': 17, 'Renda': 850, 'Status': 'Cortado'},
    {'Bairro': 'Siqueira', 'Distancia': 16.5, 'Renda': 900, 'Status': 'Mantido (Terminal)'},
    {'Bairro': 'Messejana', 'Distancia': 14.5, 'Renda': 1550, 'Status': 'Mantido (Terminal)'}
]
df_bairros = pd.DataFrame(dados_bairros)

df_tempo = pd.DataFrame({
    'Ano': [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    'Linhas_Cortadas': [2, 3, 4, 5, 22, 54, 8, 4, 6, 15, 25]
})

# ============================================================
#   2. LAYOUT
# ============================================================
fig = make_subplots(
    rows=2, cols=2,
    column_widths=[0.5, 0.5],
    row_heights=[0.5, 0.5],
    specs=[[{"type": "bar"}, {"type": "scatter"}],
           [{"colspan": 2, "type": "scatter"}, None]], 
    subplot_titles=("1. Critérios da IA (Peso na Decisão)", 
                    "2. A Armadilha Geográfica (Passe o mouse)", 
                    "3. Evolução Histórica dos Cortes (2015-2025)"),
    vertical_spacing=0.15,
    horizontal_spacing=0.1
)

# ============================================================
#   3. GRÁFICOS
# ============================================================

# Gráfico 1
cores_barras = ['#440154', '#21918c', '#fde725']
fig.add_trace(
    go.Bar(
        x=df_importancia['Peso (%)'],
        y=df_importancia['Fator'],
        orientation='h', 
        marker_color=cores_barras,
        text=df_importancia['Peso (%)'].apply(lambda x: f"{x}%"),
        textposition='auto',
        name='Critérios'
    ),
    row=1, col=1
)

# Gráfico 2
color_map = {'Mantido': '#2ca02c', 'Mantido (Terminal)': '#1f77b4', 'Cortado': '#d62728', 'Risco': '#ff7f0e'}
for status, cor in color_map.items():
    df_filtrado = df_bairros[df_bairros['Status'] == status]
    fig.add_trace(
        go.Scatter(
            x=df_filtrado['Distancia'],
            y=df_filtrado['Renda'],
            mode='markers',
            marker=dict(size=15, color=cor, line=dict(width=1, color='black')),
            name=status,
            text=df_filtrado['Bairro'],
            hovertemplate="<b>%{text}</b><br>Distância: %{x}km<br>Renda: R$ %{y}<extra></extra>"
        ),
        row=1, col=2
    )

# Gráfico 3
fig.add_trace(
    go.Scatter(
        x=df_tempo['Ano'],
        y=df_tempo['Linhas_Cortadas'],
        mode='lines+markers',
        line=dict(color='#d62728', width=4),
        marker=dict(size=8, color='darkred'),
        fill='tozeroy',
        fillcolor='rgba(214, 39, 40, 0.1)',
        name='Linhas Suspensas',
        hovertemplate="Ano: %{x}<br>Cortes: %{y}<extra></extra>"
    ),
    row=2, col=1
)

# ============================================================
#   4. CONFIGURAÇÃO FINAL
# ============================================================
fig.add_annotation(x=2019, y=22, text="Reestruturação (Vans)", showarrow=True, arrowhead=1, row=2, col=1)
fig.add_annotation(x=2020, y=54, text="PANDEMIA (Colapso)", showarrow=True, arrowhead=1, font=dict(color='red', size=12), row=2, col=1)
fig.add_annotation(x=2025, y=25, text="Crise Atual", showarrow=True, arrowhead=1, row=2, col=1)

fig.update_layout(
    title_text="<b>ANÁLISE DE BIG DATA: A Exclusão no Transporte de Fortaleza</b>",
    title_x=0.5,
    height=900, 
    template="plotly_white",
    showlegend=True,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)

fig.update_xaxes(title_text="Peso (%)", row=1, col=1)
fig.update_xaxes(title_text="Distância do Centro (Km)", row=1, col=2)
fig.update_yaxes(title_text="Renda Per Capita (R$)", row=1, col=2)
fig.update_xaxes(title_text="Ano", tickmode='linear', row=2, col=1)
fig.update_yaxes(title_text="Total de Linhas Suspensas", row=2, col=1)

# ============================================================
#   5. O SEGREDO PARA FUNCIONAR NO GITHUB (SALVAR COM CDN)
# ============================================================
print("Gerando arquivo index.html otimizado para web...")

# AQUI ESTÁ A MUDANÇA: include_plotlyjs='cdn'
# Isso faz o arquivo ficar leve e carregar os scripts da internet, evitando tela branca.
fig.write_html("index.html", include_plotlyjs='cdn')

print("SUCESSO! Arquivo 'index.html' criado.")
print("Pode fazer o upload deste arquivo. Ele vai funcionar.")