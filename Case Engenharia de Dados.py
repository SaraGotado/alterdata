# site utilizado para rodar os codigos: https://codeinterview.io/demo?lang=pyspark_project
# o codigo deverá ser colocado no main.py
# você terá até 10 min antes da máquina parar de funcionar.
# tambem coloquei no codigo a instalacao de um plugin obrigatório que não tem instalada nativamente na máquina "openpyxl"

#CAMADA SILVER

import os
import sys
import subprocess
import pandas as pd

# Instalar openpyxl se não estiver instalado
try:
    import openpyxl
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl"])

# 1. Criar pasta Silver
os.makedirs("Silver", exist_ok=True)

# 2. Leitura das abas do Excel
file_path = "e-commerce-desafio-de-dados.xlsx"

clientes = pd.read_excel(file_path, sheet_name="clientes")
modelos = pd.read_excel(file_path, sheet_name="modelos")
produtos = pd.read_excel(file_path, sheet_name="produtos")
compras = pd.read_excel(file_path, sheet_name="compras")

# 3. Join
df = compras.merge(produtos, on="produto_id") \
            .merge(modelos, on="modelo_id") \
            .merge(clientes, on="cliente_id")

# 4. Relatórios (Silver)

## 2.3.1 Quantas compras por cliente
compras_por_cliente = (
    df.groupby(["cliente_id", "nome"])
      .size()
      .reset_index(name="qtd_compras")
      .sort_values(by="qtd_compras", ascending=True)
)

## 2.3.2 Produto mais vendido
produto_mais_vendido = (
    df.groupby(["produto_id", "nome_produto"])["quantidade"]
      .sum()
      .reset_index()
      .sort_values(by="quantidade", ascending=False)
      .head(1)
)

## 2.3.3 Marca mais vendida
marca_mais_vendida = (
    df.groupby("fabricante")["quantidade"]
      .sum()
      .reset_index()
      .sort_values(by="quantidade", ascending=False)
      .head(1)
)

## 2.3.4 Valor mensal
df["data_compra"] = pd.to_datetime(df["data_compra"])
df["ano_mes"] = df["data_compra"].dt.to_period("M")
df["valor_total"] = df["quantidade"] * df["preco"]

valor_mensal = (
    df.groupby(["ano_mes", "modelo_id", "nome_modelo", "produto_id", "nome_produto"])["valor_total"]
      .sum()
      .reset_index()
      .sort_values(by="valor_total", ascending=True)
)

# 5. Salvar Silver
compras_por_cliente.to_csv("Silver/compras_por_cliente.txt", index=False, sep="\t")
produto_mais_vendido.to_csv("Silver/produto_mais_vendido.txt", index=False, sep="\t")
marca_mais_vendida.to_csv("Silver/marca_mais_vendida.txt", index=False, sep="\t")
valor_mensal.to_csv("Silver/valor_mensal.txt", index=False, sep="\t")

print("Arquivos salvos na camada Silver")

#Executar depois do codigo inicial

#CAMADA GOLD

import os
import sys
import subprocess
import pandas as pd

# Instalar openpyxl se não estiver instalado
try:
    import openpyxl
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl"])

# 1. Criar pasta Silver
os.makedirs("Silver", exist_ok=True)

# 2. Leitura das abas do Excel
file_path = "e-commerce-desafio-de-dados.xlsx"

clientes = pd.read_excel(file_path, sheet_name="clientes")
modelos = pd.read_excel(file_path, sheet_name="modelos")
produtos = pd.read_excel(file_path, sheet_name="produtos")
compras = pd.read_excel(file_path, sheet_name="compras")

# 3. Join
df = compras.merge(produtos, on="produto_id") \
            .merge(modelos, on="modelo_id") \
            .merge(clientes, on="cliente_id")

# 4. Relatórios (Silver)

## 2.3.1 Quantas compras por cliente
compras_por_cliente = (
    df.groupby(["cliente_id", "nome"])
      .size()
      .reset_index(name="qtd_compras")
      .sort_values(by="qtd_compras", ascending=True)
)

## 2.3.2 Produto mais vendido
produto_mais_vendido = (
    df.groupby(["produto_id", "nome_produto"])["quantidade"]
      .sum()
      .reset_index()
      .sort_values(by="quantidade", ascending=False)
      .head(1)
)

## 2.3.3 Marca mais vendida
marca_mais_vendida = (
    df.groupby("fabricante")["quantidade"]
      .sum()
      .reset_index()
      .sort_values(by="quantidade", ascending=False)
      .head(1)
)

## 2.3.4 Valor mensal
df["data_compra"] = pd.to_datetime(df["data_compra"])
df["ano_mes"] = df["data_compra"].dt.to_period("M")
df["valor_total"] = df["quantidade"] * df["preco"]

valor_mensal = (
    df.groupby(["ano_mes", "modelo_id", "nome_modelo", "produto_id", "nome_produto"])["valor_total"]
      .sum()
      .reset_index()
      .sort_values(by="valor_total", ascending=True)
)

# 5. Salvar Silver
compras_por_cliente.to_csv("Silver/compras_por_cliente.txt", index=False, sep="\t")
produto_mais_vendido.to_csv("Silver/produto_mais_vendido.txt", index=False, sep="\t")
marca_mais_vendida.to_csv("Silver/marca_mais_vendida.txt", index=False, sep="\t")
valor_mensal.to_csv("Silver/valor_mensal.txt", index=False, sep="\t")

print("Arquivos salvos na camada Silver")

