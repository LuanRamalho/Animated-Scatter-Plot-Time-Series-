import plotly.express as px
import pandas as pd
import numpy as np

# 1. Criação dos dados
# Geração dos dados para o DataFrame (exatamente como na imagem)
df = pd.DataFrame({
    "Time": list(range(10))*3,
    "Value": np.random.randint(1, 20, 30),
    "Category": ["A"]*10 + ["B"]*10 + ["C"]*10
})

# 2. Criação do gráfico (Plotly Express Scatter Plot animado)
fig = px.scatter(df, x="Time", y="Value", color="Category",
                 animation_frame="Time",
                 size="Value", title="Animated Scatter Plot")

# 3. Geração do arquivo HTML
# Esta linha salvará o gráfico interativo como um arquivo HTML
# no mesmo diretório do seu script Python.
fig.write_html("grafico_animado.html")

# Opcional: Se quiser exibir o gráfico no seu ambiente (notebook/IDE)
# fig.show()