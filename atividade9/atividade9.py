import pandas as pd

df = pd.read_csv('chamados.csv')

maximo = df['Quantidade_Chamados'].max()
minimo = df['Quantidade_Chamados'].min()

print(f"O maximo de chamados essa semana foi de {maximo} chamados")
print(f"O minimo de chamados essa semana foi de {minimo} chamados")

