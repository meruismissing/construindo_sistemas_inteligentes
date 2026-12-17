import pandas as pd

""" dados = {
    "produto": ["Vestido", "Sapato", "Meia-calça"],
    "quantidade": [3, 10, 8]
}


# chave: valor, palavra: significado.

df = pd.DataFrame(dados)

print(df)
"""

# # Primeiras cinco linhas
# print(df.head())

# # Quantidade de linhas e colunas
# print(df.shape)

# # Nomes das colunas
# print(df.columns)

# # Tipos de dados e quantidade de valores preenchidos
# df.info()

# # Resumo estatístico das colunas numéricas
# print(df.describe())

df = pd.read_csv("vendas.csv", encoding="utf-8")
# Primeiras cinco linhas
# print(df.head())

# # Quantidade de linhas e colunas
# print(df.shape)

# # Nomes das colunas
# print(df.columns)

# # Tipos de dados e quantidade de valores preenchidos
# df.info()

# # Resumo estatístico das colunas numéricas
# print(df.describe())

# print()

# print(df["produto"])

# print(f"Quantidade de produtos únicos: {df["produto"].nunique()}")  # 4

df["categoria"] = df["categoria"].fillna("Não informada")
print(df.isna().sum())

df["valor_total"] = df["quantidade"] * df["preco_unitario"]
print(df[["produto", "categoria", "quantidade", "preco_unitario", "valor_total"]])

faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()

print(f"Faturamento: R$ {faturamento:.2f}")
print(f"Unidades de Produtos em Estoque: {unidades}")
print(f"Média p/ registro: R$ {media_por_registro:.2f}")

receita_por_produto = (
    df.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

print(receita_por_produto)