import pandas as pd

df = pd.read_csv("trafego_rede.csv")

print(f"Media de trafego de dados: {df['Consumo_GB'].mean():.2f} GB")





