import pandas as pd

vendas_ana = pd.DataFrame({
    "Data": ["2026-07-01", "2026-07-02", "2026-07-03", "2026-07-05"],
    "Produto": ["Tênis Esportivo", "Sandália", "Bota", "Tênis Esportivo"],
    "Quantidade": [2, 1, 1, 3],
    "Valor Unitario": [199.90, 89.90, 249.90, 199.90],
})

vendas_carlos = pd.DataFrame({
    "Data": ["2026-07-01", "2026-07-02", "2026-07-04"],
    "Produto": ["Bota", "Chinelo", "Tênis Esportivo"],
    "Quantidade": [2, 5, 1],
    "Valor Unitario": [249.90, 29.90, 199.90],
})

vendas_julia = pd.DataFrame({
    "Data": ["2026-07-02", "2026-07-03", "2026-07-03", "2026-07-05"],
    "Produto": ["Sandália", "Sandália", "Chinelo", "Bota"],
    "Quantidade": [4, 2, 3, 1],
    "Valor Unitario": [89.90, 89.90, 29.90, 249.90],
})

vendas_ana.to_excel("vendas_ana.xlsx", index=False)
vendas_carlos.to_excel("vendas_carlos.xlsx", index=False)
vendas_julia.to_excel("vendas_julia.xlsx", index=False)

print("Planilhas de teste geradas com sucesso!")