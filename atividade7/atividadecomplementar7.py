import pandas as pd 

df = pd.DataFrame({
    "Funcionarios": ["Ana Clara", "Brino", "Carol", "Daniel", "Eduardo"],
    "Nota_Seguranca":  [7.5, 8.2, 6.8, 9.0, 7.9],
    "Nota_Excel": [8.0, 7.5, 6.9, 9.3, 8.1]
})

resumo = df[["Nota_Seguranca", "Nota_Excel"]].describe()

print("Resumo estatistico da nota:\n")
print(resumo)

resumo.to_csv("resumo_funcionarios.csv")
