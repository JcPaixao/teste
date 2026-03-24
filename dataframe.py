import plotly.express as px
import pandas as pd
import numpy as np

df = pd.read_csv(r'C:\Users\Pichau\Documents\Programação\teste\ecommerce_estatistica.csv', index_col=0)

fig_vendas_dist = px.histogram(df, x="Qtd_Vendidos_Cod", 
                               title="Distribuição de Quantidade de Produtos Vendidos",
                               labels={'Qtd_Vendidos_Cod': 'Qtd. Vendida (Cód.)', 'count': 'Número de Produtos'},
                               nbins=10,
                               log_y=True, 
                               template="plotly_dark") 

fig_nota_dist = px.histogram(df, x="Nota", 
                              title="Distribuição das Notas dos Produtos",
                              labels={'Nota': 'Avaliação (0-5)', 'count': 'Número de Produtos'},
                              color_discrete_sequence=['indianred'], #
                              template="plotly_dark")
fig_nota_dist.show()