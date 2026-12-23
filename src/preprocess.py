import os
import pandas as pd
#==================================================================
# 1. Extração (Data Ingestion)
#==================================================================

df = pd.read_csv("data/sales.csv")
print(df.head())
print(df.shape)
print(df.dtypes)

#==================================================================
# 2. Transformação (Data prepare)
#==================================================================

df["data"] = pd.to_datetime(df["data"],errors = "coerce")
df["mes"] = df["data"].dt.to_period("M").astype(str)
df['status'] = df['status'].str.strip().str.lower()
df = df.drop_duplicates()

df['receita'] = df['quantidade'] * df['preco_unitario']

#==================================================================
# 3. Carregamento (Data Export)
#==================================================================


#salva o DataFrame em um novo arquivo csv
df.to_csv("data/sales_clean.csv", index = False, decimal= ',',sep=';') 
print("\n[Sucesso] O dado limpo foi salvo em 'data/sales_clean.csv'")
