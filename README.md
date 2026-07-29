# consolidador-relatorios-vendas

Script em Python que consolida planilhas de vendas de múltiplos vendedores numa única base, calcula totais e gera um relatório em Excel com gráfico comparativo.

Fiz esse projeto pra treinar análise e manipulação de dados com pandas, aplicando um cenário comum em RPA: juntar informações espalhadas em várias fontes (planilhas de vendedores diferentes) numa visão consolidada, sem intervenção manual.

## O que ele faz

1. Lê todas as planilhas `.xlsx` de uma pasta informada
2. Identifica o vendedor de cada planilha pelo nome do arquivo
3. Consolida todas as vendas numa única tabela
4. Calcula o valor total de cada venda (quantidade × valor unitário)
5. Agrupa e soma o total vendido por vendedor
6. Gera um gráfico de barras comparando os vendedores (`grafico_vendas.png`)
7. Gera um relatório em Excel (`relatorio_vendas.xlsx`) com duas abas: vendas detalhadas e total por vendedor

## Tecnologias

- Python 3
- `pandas` — leitura, consolidação e análise de dados
- `matplotlib` — geração do gráfico
- `openpyxl` — leitura e escrita de arquivos Excel

## Configuração do ambiente

### Pré-requisitos

- Python 3 instalado
- Git instalado

### Instalação

```bash
git clone https://github.com/brunofaomoura-max/consolidador-relatorios-vendas.git
cd consolidador-relatorios-vendas
python -m venv venv
```

Ativar o ambiente virtual:

```bash
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Windows (Git Bash) / Linux / Mac
source venv/Scripts/activate
```

Instalar as dependências:

```bash
pip install -r requirements.txt
```

### Gerar planilhas de teste (opcional)

O repositório inclui um script que gera 3 planilhas fictícias de vendas, úteis para testar o projeto sem dados reais:

```bash
python gerar_dados_teste.py
```

Isso cria `vendas_ana.xlsx`, `vendas_carlos.xlsx` e `vendas_julia.xlsx` na pasta atual.

### Execução

```bash
python consolidador.py
```

O script vai pedir o caminho da pasta com as planilhas de vendas. Todas as planilhas `.xlsx` dessa pasta são lidas e consolidadas — não é necessário nenhum nome fixo de arquivo.

### Erros comuns

| Erro | Causa | Solução |
|---|---|---|
| `FileNotFoundError` ao informar a pasta | Caminho digitado vazio ou incorreto | Verifique se o caminho existe e foi digitado corretamente |
| `Permission denied` ao commitar (`~$arquivo.xlsx`) | Arquivo Excel aberto no momento do commit | Feche o Excel antes de rodar `git add` |
| `Import "pandas" could not be resolved` | Dependências não instaladas nesse ambiente | Rode `pip install -r requirements.txt` |

## Possíveis melhorias futuras

- Identificar o produto mais vendido
- Envio automático do relatório por e-mail (reaproveitando lógica do projeto [automacao-organizador-arquivos](https://github.com/brunofaomoura-max/automacao-organizador-arquivos))
- Suporte a planilhas CSV, além de Excel
- Gráfico adicional de vendas por produto
