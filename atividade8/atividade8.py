import pandas as pd 

df = pd.DataFrame({
    "Trimestre": ["T1", "T2", "T3", "T4"],
    "Novos_projetos": [3, 5, 7, 2]
})

df['Faturamento_Previsto_R$'] = 1200 * df['Novos_projetos'] + 5000

print(df)

df.to_csv('previsao_faturamento.csv', index=False)

print("\nArquivo 'previsao_faturamento.csv' salvo com sucesso!")

