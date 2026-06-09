import pandas as pd 

df = pd.DataFrame({
    "Trimestre": ["T1", "T2", "T3", "T4"],
    "Novos_Alunos": [20, 7, 11, 15]
})

df['Faturamento_Previsto_R$'] = 350 * df['Novos_Alunos'] + 8000

print(df)

df.to_csv('previsao_cursos.csv', index=False)

print("\nArquivo 'previsao_cursos.csv' salvo com sucesso!")
