import pandas as pd
import numpy as np

df = pd.read_excel(r"Arq para manipular com pandas\Programação.xlsx")

print(df)
#parametros que posso usar 
#skiprows = pular linhas
#usecols = pular colunas
#sheet_name = nome da planilha
#header = qual linha eh o cabecalho
#skipfooter = pular linhas no final

print(df.head(3))#imprime as 3 primeiras linhas

#Remover os NAN

df = df.dropna()
print(df)

#Setar Coluna de dias como index

df.set_index('Dias', inplace=True)
print(df)