-- ============================================================================
-- analise-dados-sql — Consultas SQL sobre base simulada de vendas
-- Empresa fictícia: "Varejo Horizonte" (dados gerados por gerar_base.py)
-- Banco: SQLite (base.db) | Período: jan/2025 a dez/2025
-- 14 queries organizadas por nível, cada uma precedida de uma pergunta de
-- negócio. Rode com:  sqlite3 base.db < queries.sql
--              ou:   python3 executar_queries.py
-- ============================================================================

-- ============================================================================
-- NÍVEL BÁSICO — SELECT, WHERE, ORDER BY, agregações simples
-- ============================================================================

-- Q01 — Pergunta de negócio: Quais são os 10 produtos mais caros do catálogo?
-- Demonstra: SELECT, ORDER BY DESC, LIMIT.
SELECT
    id,
    nome,
    categoria,
    preco_unitario AS preco,
    custo_unitario AS custo
FROM produtos
ORDER BY preco_unitario DESC
LIMIT 10;

-- Q02 — Pergunta de negócio: Quais clientes são do estado de São Paulo?
-- Demonstra: SELECT, WHERE com igualdade, ORDER BY alfabético.
SELECT
    id,
    nome,
    cidade,
    estado,
    segmento
FROM clientes
WHERE estado = 'SP'
ORDER BY nome
LIMIT 15;

-- Q03 — Pergunta de negócio: Qual foi a receita total, o ticket médio por
-- pedido e quantos pedidos foram concluídos em 2025?
-- Demonstra: COUNT, SUM, AVG e aritmética dentro da agregação (quantidade x
-- preço com desconto). Considera apenas pedidos com status 'Concluído'.
SELECT
    COUNT(DISTINCT p.id) AS total_pedidos_concluidos,
    SUM(i.quantidade) AS total_itens_vendidos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
        AS receita_total,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0))
        / COUNT(DISTINCT p.id), 2) AS ticket_medio_por_pedido
FROM pedidos p
JOIN itens_pedido i ON i.pedido_id = p.id
WHERE p.status = 'Concluído';

-- Q04 — Pergunta de negócio: Qual é o preço médio, o menor e o maior preço
-- do catálogo, e quantos produtos existem?
-- Demonstra: COUNT, AVG, MIN, MAX.
SELECT
    COUNT(*) AS total_produtos,
    ROUND(AVG(preco_unitario), 2) AS preco_medio,
    MIN(preco_unitario) AS menor_preco,
    MAX(preco_unitario) AS maior_preco,
    ROUND(AVG(preco_unitario - custo_unitario), 2) AS margem_media_rs
FROM produtos;

-- Q05 — Pergunta de negócio: Quais foram os 10 pedidos online mais recentes?
-- Demonstra: WHERE com dois filtros (canal e status), ORDER BY de data DESC.
SELECT
    id AS pedido_id,
    cliente_id,
    data_pedido,
    canal,
    status
FROM pedidos
WHERE canal = 'Online'
  AND status = 'Concluído'
ORDER BY data_pedido DESC
LIMIT 10;

-- ============================================================================
-- NÍVEL INTERMEDIÁRIO — GROUP BY, HAVING, JOINs, CASE WHEN, funções de data
-- ============================================================================

-- Q06 — Pergunta de negócio: Qual categoria de produto gera mais receita?
-- Demonstra: JOIN entre 3 tabelas, GROUP BY, SUM, ORDER BY.
SELECT
    pr.categoria,
    COUNT(DISTINCT p.id) AS pedidos,
    SUM(i.quantidade) AS itens_vendidos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
        AS receita
FROM pedidos p
JOIN itens_pedido i ON i.pedido_id = p.id
JOIN produtos pr ON pr.id = i.produto_id
WHERE p.status = 'Concluído'
GROUP BY pr.categoria
ORDER BY receita DESC;

-- Q07 — Pergunta de negócio: Como a receita se comportou mês a mês em 2025?
-- Demonstra: função de data strftime('%Y-%m'), GROUP BY por mês.
SELECT
    strftime('%Y-%m', p.data_pedido) AS mes,
    COUNT(DISTINCT p.id) AS pedidos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
        AS receita
FROM pedidos p
JOIN itens_pedido i ON i.pedido_id = p.id
WHERE p.status = 'Concluído'
GROUP BY strftime('%Y-%m', p.data_pedido)
ORDER BY mes;

-- Q08 — Pergunta de negócio: Quem são os 10 clientes que mais compraram
-- (em receita) e qual o segmento de cada um?
-- Demonstra: JOIN, GROUP BY, HAVING para filtrar grupos, ORDER BY, LIMIT.
SELECT
    c.id AS cliente_id,
    c.nome AS cliente,
    c.segmento,
    COUNT(DISTINCT p.id) AS pedidos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
        AS receita_total
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
JOIN itens_pedido i ON i.pedido_id = p.id
WHERE p.status = 'Concluído'
GROUP BY c.id, c.nome, c.segmento
HAVING receita_total > 10000
ORDER BY receita_total DESC
LIMIT 10;

-- Q09 — Pergunta de negócio: Qual é o ticket médio por canal de venda e como
-- cada canal se classifica (Alto / Médio / Baixo)?
-- Demonstra: CASE WHEN para classificar o resultado da agregação.
SELECT
    p.canal,
    COUNT(DISTINCT p.id) AS pedidos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0))
        / COUNT(DISTINCT p.id), 2) AS ticket_medio,
    CASE
        WHEN SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0))
            / COUNT(DISTINCT p.id) >= 1500 THEN 'Alto'
        WHEN SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0))
            / COUNT(DISTINCT p.id) >= 800 THEN 'Médio'
        ELSE 'Baixo'
    END AS classificacao_ticket
FROM pedidos p
JOIN itens_pedido i ON i.pedido_id = p.id
WHERE p.status = 'Concluído'
GROUP BY p.canal
ORDER BY ticket_medio DESC;

-- Q10 — Pergunta de negócio: Quais estados concentram as vendas e quais têm
-- mais de 50 pedidos concluídos?
-- Demonstra: JOIN, GROUP BY, HAVING com COUNT, funções de data (ano).
SELECT
    c.estado,
    COUNT(DISTINCT p.id) AS pedidos,
    COUNT(DISTINCT c.id) AS clientes_ativos,
    ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
        AS receita
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
JOIN itens_pedido i ON i.pedido_id = p.id
WHERE p.status = 'Concluído'
  AND strftime('%Y', p.data_pedido) = '2025'
GROUP BY c.estado
HAVING COUNT(DISTINCT p.id) > 50
ORDER BY receita DESC;

-- ============================================================================
-- NÍVEL AVANÇADO — CTEs, subqueries, window functions, participação e ranking
-- ============================================================================

-- Q11 — Pergunta de negócio: Qual é o ranking de produtos por receita e qual
-- a participação (%) de cada produto na receita total?
-- Demonstra: CTE, window functions RANK() e SUM() OVER (), cálculo de %.
WITH receita_produto AS (
    SELECT
        pr.id AS produto_id,
        pr.nome AS produto,
        pr.categoria,
        ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
            AS receita
    FROM pedidos p
    JOIN itens_pedido i ON i.pedido_id = p.id
    JOIN produtos pr ON pr.id = i.produto_id
    WHERE p.status = 'Concluído'
    GROUP BY pr.id, pr.nome, pr.categoria
)
SELECT
    produto,
    categoria,
    receita,
    RANK() OVER (ORDER BY receita DESC) AS ranking_receita,
    ROUND(100.0 * receita / SUM(receita) OVER (), 2) AS participacao_pct
FROM receita_produto
ORDER BY ranking_receita
LIMIT 10;

-- Q12 — Pergunta de negócio: Quais são os 3 produtos mais vendidos de CADA
-- categoria (em receita)?
-- Demonstra: CTE + ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...).
WITH receita_produto AS (
    SELECT
        pr.categoria,
        pr.nome AS produto,
        ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
            AS receita
    FROM pedidos p
    JOIN itens_pedido i ON i.pedido_id = p.id
    JOIN produtos pr ON pr.id = i.produto_id
    WHERE p.status = 'Concluído'
    GROUP BY pr.categoria, pr.nome
),
ranqueado AS (
    SELECT
        categoria,
        produto,
        receita,
        ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY receita DESC) AS posicao
    FROM receita_produto
)
SELECT categoria, produto, receita, posicao
FROM ranqueado
WHERE posicao <= 3
ORDER BY categoria, posicao;

-- Q13 — Pergunta de negócio: Qual é a receita acumulada ao longo de 2025 e
-- qual foi o crescimento mês a mês?
-- Demonstra: CTE, SUM() OVER (ORDER BY) acumulado, LAG() para o mês anterior.
WITH receita_mes AS (
    SELECT
        strftime('%Y-%m', p.data_pedido) AS mes,
        ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
            AS receita
    FROM pedidos p
    JOIN itens_pedido i ON i.pedido_id = p.id
    WHERE p.status = 'Concluído'
    GROUP BY strftime('%Y-%m', p.data_pedido)
)
SELECT
    mes,
    receita,
    ROUND(SUM(receita) OVER (ORDER BY mes), 2) AS receita_acumulada,
    LAG(receita) OVER (ORDER BY mes) AS receita_mes_anterior,
    ROUND(100.0 * (receita - LAG(receita) OVER (ORDER BY mes))
        / LAG(receita) OVER (ORDER BY mes), 2) AS crescimento_pct
FROM receita_mes
ORDER BY mes;

-- Q14 — Pergunta de negócio: Quais clientes compraram acima da média (em
-- receita) e quanto cada um representa do total?
-- Demonstra: CTE, subquery escalar (média geral), filtro contra a média,
-- participação % com window function.
WITH receita_cliente AS (
    SELECT
        c.id AS cliente_id,
        c.nome AS cliente,
        c.segmento,
        ROUND(SUM(i.quantidade * i.preco_unitario * (1 - i.desconto_pct / 100.0)), 2)
            AS receita
    FROM clientes c
    JOIN pedidos p ON p.cliente_id = c.id
    JOIN itens_pedido i ON i.pedido_id = p.id
    WHERE p.status = 'Concluído'
    GROUP BY c.id, c.nome, c.segmento
),
totais AS (
    SELECT
        SUM(receita) AS receita_total,
        AVG(receita) AS receita_media
    FROM receita_cliente
)
SELECT
    rc.cliente,
    rc.segmento,
    rc.receita,
    ROUND(100.0 * rc.receita / t.receita_total, 2) AS participacao_pct_receita_total,
    ROUND(t.receita_media, 2) AS receita_media_clientes
FROM receita_cliente rc
CROSS JOIN totais t
WHERE rc.receita > t.receita_media
ORDER BY rc.receita DESC;
