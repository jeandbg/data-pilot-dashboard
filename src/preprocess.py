import os
import pandas as pd


# ===============================================
# 1 . EXTRAÇÃO (Extract / Data Ingestion)
# ===============================================
# o professor usou os termos EXTRAÇÃO - TRANSFORMAÇÃO - CARREGAMENTO porque são a tradução
# do que se designa ETL (o que está em parênteses: Extract, Transform, Load)

df = pd.read_csv("data/sales.csv")

titulo = "DIAGNÓSTICO INICIAL"
print(f" {titulo} ".center(50, "-"))
print("\n")

print(df.head())

print("\n")

print(df.info())

print("\n")
print("-"*50)

# fiz modificações no código aqui, a apresentação dos dados estava muito 'compacta'
# os dados que o professor coletou no preprocess estariam melhor descritos no df.info()

# ===============================================
# 2 . TRANSFORMAÇÃO (Transform / Data Prep)
# ===============================================


df['data'] = pd.to_datetime(df['data'], errors='coerce')
# errors="coerce" transforma datas inválidas em nulo (NaT)

df['mes'] = df['data'].dt.to_period('M').astype(str)
# criamos a variável 'mes' no formato 2026-07 

df['status'] = df['status'].str.strip().str.lower()
# padronizamos todos os textos em minúsculo

df = df.drop_duplicates()
# remove todas as linhas duplicadas

df['receita'] = df['quantidade'] * df['preco_unitario']
# Engenharia de atributos - calculamos o faturamento total por linha de venda

# ===============================================
# 3 . CARREGAMENTO (Load / Data Export)
# ===============================================

df.to_csv("data/sales_clean.csv", index=False, decimal=",", sep=";")
print("\n[SUCESSO] O dado limpo foi salvo em 'sales_clean.csv'")
# index = False pra não criar um índice, assumir o índice suposto dos dados
# decimal = ',' define o vírgula em vez do ponto para decimal. É útil também porque os dados originais 
#       são separados por vírgula
# sep=";" previne que os dados sejam separados por vírgula (fica ponto e vírgula)
#
# Tem que cuidar essas questões quando for importar esse sales_clean.csv 


