import pandas as pd 

df = pd.read_csv("consumo_energia.csv")

print(f"Media de consumo de energia: {df['Consumo_kWh'].mean():.2f} kWh")




