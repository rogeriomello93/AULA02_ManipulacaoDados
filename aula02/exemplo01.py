import pandas as pd

#recebendo os dados

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
# # print(df_vendas.head(10))
# print(df_vendas[['Produto', 'Faturamento Total (R$)']]) #exibe mais uma serie 



# print('\n\nTotal do Faturamento')
# print(f'Total: R${df_vendas['Faturamento Total (R$)'].sum()}')


print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')


print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nMedia Valor de Faturamento')
print(f'Valor: R$ {round(df_vendas['Faturamento Total (R$)'].mean(), 2)}') #mean = media 

print('\n\nProdutos com nivel de satisfação alto')
print(df_vendas[df_vendas['Satisfacao'] == "ALTO"])