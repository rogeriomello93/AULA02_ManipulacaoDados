import pandas as pd

df_dados = pd.read_excel('./aula02/vendas_roupas.xlsx')

print('\nUnidades vendidas no periodo: ')
print(f'Total: {df_dados['Unidades Vendidas'].sum()}')

print('\nMedia de preço dos produtos:')
print(f'Media: R$ {df_dados['Preco por Unidade (R$)'].mean()}')

print('\n Maior e menor preço dos produtos:')
print(f'R$ {df_dados['Preco por Unidade (R$)'].max()}')
print(f'R$ {df_dados['Preco por Unidade (R$)'].min()}')

print('\nValor de Faturamento: ')
print(f'R$ {df_dados['Faturamento Total (R$)'].sum()}')

print('\nProdutos com avaliação baixa: ')
print(df_dados[df_dados['Satisfacao'] == "BAIXO"])

media = df_dados['Faturamento Total (R$)'].mean()
print('\nFaturamento acima da media: ')
print(f'\nA média é {media}')
print(df_dados[df_dados['Faturamento Total (R$)']> media])