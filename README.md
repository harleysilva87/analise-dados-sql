# Análise de Dados com SQL — Vendas (base simulada)

Projeto de portfólio de **Harley Silva — Analista de Dados / BI**.
Consultas SQL sobre uma base de vendas **simulada**, respondendo a perguntas
de negócio em três níveis de dificuldade.

> ⚠️ **AVISO — dados fictícios:** todos os dados deste projeto foram gerados
> artificialmente pelo script `gerar_base.py` para fins de portfólio. A empresa
> ("Varejo Horizonte"), os clientes, os produtos e os pedidos **não existem** e
> **não são dados reais de nenhuma empresa**. Este projeto **não foi feito na
> EMS, na 3M, na Bosch** nem em qualquer outra empresa real, e não afirma isso.

## Objetivo

Demonstrar domínio prático de SQL aplicado a análise de vendas: da consulta
simples à análise com CTEs e window functions, sempre partindo de uma pergunta
de negócio — como é feito no dia a dia de um Analista de Dados / BI.

## O que o projeto demonstra

- **SQL básico:** `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, agregações
  `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.
- **SQL intermediário:** `GROUP BY`, `HAVING`, `JOINs` entre 3–4 tabelas,
  `CASE WHEN`, funções de data (`strftime`).
- **SQL avançado:** CTEs (`WITH`), subqueries, window functions (`RANK()`,
  `ROW_NUMBER() OVER (PARTITION BY ...)`, `SUM() OVER ()`, `LAG()`),
  cálculo de participação (%) e receita acumulada.
- **Boas práticas:** cada query é precedida da pergunta de negócio que ela
  responde; valores monetários consideram quantidade × preço com desconto e
  apenas pedidos com status `'Concluído'`.

## Perguntas de negócio

### Básico (Q01–Q05)

| Query | Pergunta |
|-------|----------|
| Q01 | Quais são os 10 produtos mais caros do catálogo? |
| Q02 | Quais clientes são do estado de São Paulo? |
| Q03 | Qual foi a receita total, o ticket médio por pedido e quantos pedidos foram concluídos em 2025? |
| Q04 | Qual é o preço médio, o menor e o maior preço do catálogo, e quantos produtos existem? |
| Q05 | Quais foram os 10 pedidos online mais recentes? |

### Intermediário (Q06–Q10)

| Query | Pergunta |
|-------|----------|
| Q06 | Qual categoria de produto gera mais receita? |
| Q07 | Como a receita se comportou mês a mês em 2025? |
| Q08 | Quem são os 10 clientes que mais compraram (em receita) e qual o segmento de cada um? |
| Q09 | Qual é o ticket médio por canal de venda e como cada canal se classifica (Alto / Médio / Baixo)? |
| Q10 | Quais estados concentram as vendas e quais têm mais de 50 pedidos concluídos? |

### Avançado (Q11–Q14)

| Query | Pergunta |
|-------|----------|
| Q11 | Qual é o ranking de produtos por receita e qual a participação (%) de cada produto na receita total? |
| Q12 | Quais são os 3 produtos mais vendidos de CADA categoria (em receita)? |
| Q13 | Qual é a receita acumulada ao longo de 2025 e qual foi o crescimento mês a mês? |
| Q14 | Quais clientes compraram acima da média (em receita) e quanto cada um representa do total? |

### Principais achados (base simulada)

- Receita total de pedidos concluídos em 2025: **R$ 1.426.651,33**
  (605 pedidos, ticket médio de **R$ 2.358,10**).
- Categoria líder: **Eletrônicos (R$ 481.802,92)**, seguida de
  Eletrodomésticos (R$ 385.676,41).
- Produto líder: **Notebook Pro 14" (R$ 205.788,57 — 14,42% da receita)**.
- Maior cliente: **Lucas Moreira (R$ 52.765,66)**; 34 clientes compraram
  acima da receita média por cliente (R$ 17.833,14).
- Estado com mais receita: **SP (R$ 491.505,33)**.

## Como rodar

Pré-requisitos: `python3` e `sqlite3` (não é preciso instalar nada além disso).

```bash
# 1. (Re)criar a base de dados simulada — seed fixo, resultado reprodutível
python3 gerar_base.py

# 2a. Executar todas as queries com formatação e validação (recomendado)
python3 executar_queries.py

# 2b. Ou direto pelo sqlite3
sqlite3 base.db < queries.sql
```

`executar_queries.py` executa as 14 queries do `queries.sql` contra o
`base.db`, imprime os resultados formatados e retorna erro se qualquer query
falhar.

## Estrutura de arquivos

| Arquivo | Descrição |
|---------|-----------|
| `gerar_base.py` | Gera a base simulada `base.db` (SQLite) com seed fixo (42): 80 clientes, 30 produtos, 900 pedidos e 1.435 itens, de jan/2025 a dez/2025. |
| `base.db` | Banco SQLite gerado pelo script acima (recriável a qualquer momento). |
| `queries.sql` | As 14 consultas SQL comentadas, organizadas por nível, cada uma com sua pergunta de negócio. |
| `executar_queries.py` | Executa todas as queries de `queries.sql` contra `base.db` e imprime/confere os resultados. |
| `resultados.md` | Saída real de cada query (valores obtidos ao rodar contra a base gerada). |
| `README.md` | Este arquivo. |

## Modelo de dados

```
clientes (id, nome, cidade, estado, segmento, data_cadastro)
produtos (id, nome, categoria, preco_unitario, custo_unitario)
pedidos  (id, cliente_id → clientes, data_pedido, canal, status)
itens_pedido (id, pedido_id → pedidos, produto_id → produtos,
              quantidade, preco_unitario, desconto_pct)
```

- **Receita de um item** = `quantidade * preco_unitario * (1 - desconto_pct / 100)`.
- Análises de receita consideram apenas pedidos com `status = 'Concluído'`
  (cancelados e pendentes ficam fora dos totais).
- Canais: Online, Loja Física, Representante. Segmentos de cliente: Varejo,
  Atacado, E-commerce, Corporativo.
