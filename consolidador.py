import os
import pandas as pd
import matplotlib.pyplot as plt

pasta = input("Digite o caminho da pasta com as planilhas de vendas: ")
arquivos = os.listdir(pasta)
planilhas = []

for arquivo in arquivos:
    if arquivo.endswith(".xlsx"):
        planilhas.append(arquivo)

print(planilhas)

tabelas = []
for planilha in planilhas:
    caminho_completo = os.path.join(pasta, planilha)
    tabela = pd.read_excel(caminho_completo)
    nome_vendedor = planilha.replace("vendas_", "").replace(".xlsx", "")
    tabela["Vendedor"] = nome_vendedor
    tabelas.append(tabela)

vendas_consolidadas = pd.concat(tabelas, ignore_index=True)
vendas_consolidadas["Valor Total"] = vendas_consolidadas["Quantidade"] * vendas_consolidadas["Valor Unitario"]
print(vendas_consolidadas)

total_por_vendedor = vendas_consolidadas.groupby("Vendedor")["Valor Total"].sum()
print(total_por_vendedor)

total_por_vendedor.plot(kind="bar")
plt.title("Total de Vendas por Vendedor")
plt.xlabel("Vendedor")
plt.ylabel("Valor Total (R$)")
plt.tight_layout()
plt.savefig("grafico_vendas.png")
print("Gráfico salvo como grafico_vendas.png")

with pd.ExcelWriter("relatorio_vendas.xlsx") as writer:
    vendas_consolidadas.to_excel(writer, sheet_name="Vendas Detalhadas", index=False)
    total_por_vendedor.to_excel(writer, sheet_name="Total por Vendedor")

print("Relatorio salvo como relatorio_vendas.xlsx")