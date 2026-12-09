import pandas as pd
import numpy as np

df_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

# print(df_custo.head())
# Produto  Preco de Compra (R$)  Imposto (%)  Frete (R$)  Taxa Operacional (R$)
# Preparando os dados:
df_custo['Custo Total (R$)'] = round((
    df_custo['Preco de Compra (R$)'] + 
    (df_custo['Preco de Compra (R$)'] * df_custo['Imposto (%)'] / 100) + 
    df_custo['Frete (R$)'] + 
    df_custo['Taxa Operacional (R$)']
), 2)
print('\n\nExibindo custos dos produtos: ')
print(df_custo[['Produto','Custo Total (R$)']])

# Numpy
#Biblioteca para trabalhar com calculos no python

# Array Numpy - Ganho de performance 

array_custo_total = np.array(df_custo['Custo Total (R$)'])

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

print(f'Media: {media:.2f}')
print(f'Mediana: {mediana:.2f}')

# Obtendo quartis

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.5) # igual a mediana
q3 = np.quantile(array_custo_total, 0.75) 

print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')
