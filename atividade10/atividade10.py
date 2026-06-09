import pandas as pd

df = pd.DataFrame({
    "Provedor": ["NuvemX", "CloudMax", "DataSky"],
    "Preco_Mensal_R$": [49.90, 79.90, 99.65],
    "Espaco_GB": [100, 250, 500]
})

df['Custo_Por_GB_R$'] = df['Preco_Mensal_R$'] / df['Espaco_GB']

print(df)

df.to_csv('analise_nuvem.csv', index=False)

print("\nArquivo 'analise_nuvem.csv' salvo com sucesso!")



