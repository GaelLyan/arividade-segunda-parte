import pandas as pd 

df = pd.DataFrame({
    "Alunos": ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"],
    "Nota_Logica": [8.5, 7.0, 9.2, 6.8, 8.0],
    "Nota_Python": [9.0, 6.5, 8.8, 7.2, 8.5]
})

resumo = df[["Nota_Logica", "Nota_Python"]].describe()

print("Resumo estatistico da nota:\n")
print(resumo)

resumo.to_csv("resumo_desempenho.csv")
