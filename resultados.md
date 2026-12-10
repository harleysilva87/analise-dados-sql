# Resultados esperados — analise-dados-sql

Saída **real** de cada uma das 14 queries de `queries.sql`, obtida ao rodar `python3 executar_queries.py` contra a base `base.db` gerada por `gerar_base.py` (seed fixo 42, período jan/2025–dez/2025).

> Todos os dados são **simulados/fictícios** (empresa inventada "Varejo Horizonte"). Não são dados reais de nenhuma empresa.

## Resumo da base

- Clientes: 80 | Produtos: 30 | Pedidos: 900 | Itens de pedido: 1.435
- Pedidos concluídos: 605 | Itens vendidos (concluídos): 1.773
- Receita total (pedidos concluídos): **R$ 1.426.651,33**
- Ticket médio por pedido concluído: **R$ 2.358,10**

---

## Nível Básico

### Q01 — Quais são os 10 produtos mais caros do catálogo?

*Demonstra: SELECT, ORDER BY DESC, LIMIT.*

```text
id | nome                      | categoria        | preco   | custo 
---+---------------------------+------------------+---------+-------
1  | Notebook Pro 14"          | Eletrônicos      | 3432.67 | 2400.0
19 | Geladeira Frost Free      | Eletrodomésticos | 3390.85 | 2100.0
2  | Smartphone X20            | Eletrônicos      | 2266.41 | 1500.0
12 | Sofá 3 Lugares            | Móveis           | 2173.49 | 1250.0
26 | Bicicleta Aro 29          | Esporte e Lazer  | 1827.1  | 1100.0
14 | Aspirador Robô            | Eletrodomésticos | 1735.6  | 1050.0
9  | Cadeira Ergonômica        | Móveis           | 1349.16 | 720.0 
3  | Monitor LED 27"           | Eletrônicos      | 1156.72 | 780.0 
10 | Mesa de Escritório        | Móveis           | 905.8   | 480.0 
8  | Impressora Multifuncional | Eletrônicos      | 894.99  | 560.0 
(10 linha(s))
```

### Q02 — Quais clientes são do estado de São Paulo?

*Demonstra: SELECT, WHERE com igualdade, ORDER BY alfabético.*

```text
id | nome              | cidade         | estado | segmento   
---+-------------------+----------------+--------+------------
60 | Ana Souza         | Hortolândia    | SP     | Atacado    
63 | Daniela Correia   | Ribeirão Preto | SP     | Atacado    
37 | Daniela Mendes    | São Paulo      | SP     | Varejo     
64 | Daniela Silva     | Santos         | SP     | E-commerce 
33 | Diego Almeida     | Hortolândia    | SP     | Varejo     
61 | Eduardo Costa     | São Paulo      | SP     | E-commerce 
47 | Felipe Ferreira   | Hortolândia    | SP     | Varejo     
2  | Gabriela Teixeira | Hortolândia    | SP     | Corporativo
8  | Henrique Dias     | Hortolândia    | SP     | E-commerce 
59 | Isabela Carvalho  | Santos         | SP     | Corporativo
53 | Isabela Rocha     | Hortolândia    | SP     | Atacado    
17 | João Carvalho     | Ribeirão Preto | SP     | Atacado    
36 | Mariana Souza     | Sorocaba       | SP     | Corporativo
12 | Nicolas Carvalho  | Hortolândia    | SP     | Atacado    
6  | Nicolas Martins   | Sorocaba       | SP     | Varejo     
(15 linha(s))
```

### Q03 — Qual foi a receita total, o ticket médio por pedido e quantos pedidos foram concluídos em 2025?

*Demonstra: COUNT, SUM, AVG e aritmética dentro da agregação (quantidade x*

```text
total_pedidos_concluidos | total_itens_vendidos | receita_total | ticket_medio_por_pedido
-------------------------+----------------------+---------------+------------------------
605                      | 1773                 | 1426651.33    | 2358.1                 
(1 linha(s))
```

### Q04 — Qual é o preço médio, o menor e o maior preço do catálogo, e quantos produtos existem?

*Demonstra: COUNT, AVG, MIN, MAX.*

```text
total_produtos | preco_medio | menor_preco | maior_preco | margem_media_rs
---------------+-------------+-------------+-------------+----------------
30             | 824.66      | 76.78       | 3432.67     | 333.46         
(1 linha(s))
```

### Q05 — Quais foram os 10 pedidos online mais recentes?

*Demonstra: WHERE com dois filtros (canal e status), ORDER BY de data DESC.*

```text
pedido_id | cliente_id | data_pedido | canal  | status   
----------+------------+-------------+--------+----------
766       | 41         | 2025-12-30  | Online | Concluído
403       | 10         | 2025-12-29  | Online | Concluído
847       | 64         | 2025-12-27  | Online | Concluído
296       | 39         | 2025-12-27  | Online | Concluído
264       | 12         | 2025-12-27  | Online | Concluído
514       | 59         | 2025-12-26  | Online | Concluído
256       | 17         | 2025-12-26  | Online | Concluído
481       | 33         | 2025-12-25  | Online | Concluído
752       | 21         | 2025-12-24  | Online | Concluído
125       | 60         | 2025-12-23  | Online | Concluído
(10 linha(s))
```

## Nível Intermediário

### Q06 — Qual categoria de produto gera mais receita?

*Demonstra: JOIN entre 3 tabelas, GROUP BY, SUM, ORDER BY.*

```text
categoria        | pedidos | itens_vendidos | receita  
-----------------+---------+----------------+----------
Eletrônicos      | 217     | 423            | 481802.92
Eletrodomésticos | 171     | 340            | 385676.41
Móveis           | 148     | 312            | 314368.09
Esporte e Lazer  | 148     | 294            | 166523.44
Vestuário        | 156     | 317            | 70390.24 
Livros           | 47      | 87             | 7890.23  
(6 linha(s))
```

### Q07 — Como a receita se comportou mês a mês em 2025?

*Demonstra: função de data strftime('%Y-%m'), GROUP BY por mês.*

```text
mes     | pedidos | receita  
--------+---------+----------
2025-01 | 47      | 90187.09 
2025-02 | 44      | 91730.82 
2025-03 | 50      | 164663.87
2025-04 | 45      | 89818.7  
2025-05 | 43      | 125526.49
2025-06 | 54      | 117803.01
2025-07 | 55      | 124594.54
2025-08 | 43      | 101857.8 
2025-09 | 62      | 161280.79
2025-10 | 56      | 108698.17
2025-11 | 48      | 116124.79
2025-12 | 58      | 134365.25
(12 linha(s))
```

### Q08 — Quem são os 10 clientes que mais compraram (em receita) e qual o segmento de cada um?

*Demonstra: JOIN, GROUP BY, HAVING para filtrar grupos, ORDER BY, LIMIT.*

```text
cliente_id | cliente          | segmento    | pedidos | receita_total
-----------+------------------+-------------+---------+--------------
70         | Lucas Moreira    | Varejo      | 13      | 52765.66     
59         | Isabela Carvalho | Corporativo | 11      | 42737.82     
80         | Sofia Cardoso    | Varejo      | 12      | 42386.08     
10         | Olivia Gomes     | Atacado     | 9       | 40574.79     
36         | Mariana Souza    | Corporativo | 13      | 37234.43     
51         | Thiago Mendes    | Varejo      | 10      | 32510.3      
73         | Ana Cardoso      | Atacado     | 12      | 32362.65     
11         | Rodrigo Mendes   | Atacado     | 10      | 30716.25     
63         | Daniela Correia  | Atacado     | 8       | 30638.0      
61         | Eduardo Costa    | E-commerce  | 9       | 30227.56     
(10 linha(s))
```

### Q09 — Qual é o ticket médio por canal de venda e como cada canal se classifica (Alto / Médio / Baixo)?

*Demonstra: CASE WHEN para classificar o resultado da agregação.*

```text
canal         | pedidos | ticket_medio | classificacao_ticket
--------------+---------+--------------+---------------------
Online        | 210     | 2517.59      | Alto                
Loja Física   | 186     | 2320.86      | Alto                
Representante | 209     | 2230.99      | Alto                
(3 linha(s))
```

### Q10 — Quais estados concentram as vendas e quais têm mais de 50 pedidos concluídos?

*Demonstra: JOIN, GROUP BY, HAVING com COUNT, funções de data (ano).*

```text
estado | pedidos | clientes_ativos | receita  
-------+---------+-----------------+----------
SP     | 187     | 23              | 491505.33
RS     | 84      | 10              | 198801.96
PR     | 89      | 13              | 177716.98
MG     | 60      | 10              | 151621.23
PE     | 55      | 7               | 133155.76
(5 linha(s))
```

## Nível Avançado

### Q11 — Qual é o ranking de produtos por receita e qual a participação (%) de cada produto na receita total?

*Demonstra: CTE, window functions RANK() e SUM() OVER (), cálculo de %.*

```text
produto                   | categoria        | receita   | ranking_receita | participacao_pct
--------------------------+------------------+-----------+-----------------+-----------------
Notebook Pro 14"          | Eletrônicos      | 205788.57 | 1               | 14.42           
Geladeira Frost Free      | Eletrodomésticos | 168355.7  | 2               | 11.8            
Bicicleta Aro 29          | Esporte e Lazer  | 132190.68 | 3               | 9.27            
Sofá 3 Lugares            | Móveis           | 120520.02 | 4               | 8.45            
Aspirador Robô            | Eletrodomésticos | 115938.08 | 5               | 8.13            
Smartphone X20            | Eletrônicos      | 115360.27 | 6               | 8.09            
Cadeira Ergonômica        | Móveis           | 81556.72  | 7               | 5.72            
Mesa de Escritório        | Móveis           | 71286.46  | 8               | 5.0             
Impressora Multifuncional | Eletrônicos      | 58219.1   | 9               | 4.08            
Monitor LED 27"           | Eletrônicos      | 52630.76  | 10              | 3.69            
(10 linha(s))
```

### Q12 — Quais são os 3 produtos mais vendidos de CADA categoria (em receita)?

*Demonstra: CTE + ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...).*

```text
categoria        | produto                   | receita   | posicao
-----------------+---------------------------+-----------+--------
Eletrodomésticos | Geladeira Frost Free      | 168355.7  | 1      
Eletrodomésticos | Aspirador Robô            | 115938.08 | 2      
Eletrodomésticos | Cafeteira Espresso        | 38528.4   | 3      
Eletrônicos      | Notebook Pro 14"          | 205788.57 | 1      
Eletrônicos      | Smartphone X20            | 115360.27 | 2      
Eletrônicos      | Impressora Multifuncional | 58219.1   | 3      
Esporte e Lazer  | Bicicleta Aro 29          | 132190.68 | 1      
Esporte e Lazer  | Kit Halteres 10kg         | 16778.33  | 2      
Esporte e Lazer  | Bola de Futebol           | 10165.54  | 3      
Livros           | Livro: SQL na Prática     | 4026.53   | 1      
Livros           | Livro: Python para Dados  | 3863.7    | 2      
Móveis           | Sofá 3 Lugares            | 120520.02 | 1      
Móveis           | Cadeira Ergonômica        | 81556.72  | 2      
Móveis           | Mesa de Escritório        | 71286.46  | 3      
Vestuário        | Tênis Running             | 20015.54  | 1      
Vestuário        | Mochila Urban 20L         | 15626.83  | 2      
Vestuário        | Jaqueta Corta-Vento       | 15492.88  | 3      
(17 linha(s))
```

### Q13 — Qual é a receita acumulada ao longo de 2025 e qual foi o crescimento mês a mês?

*Demonstra: CTE, SUM() OVER (ORDER BY) acumulado, LAG() para o mês anterior.*

```text
mes     | receita   | receita_acumulada | receita_mes_anterior | crescimento_pct
--------+-----------+-------------------+----------------------+----------------
2025-01 | 90187.09  | 90187.09          | NULL                 | NULL           
2025-02 | 91730.82  | 181917.91         | 90187.09             | 1.71           
2025-03 | 164663.87 | 346581.78         | 91730.82             | 79.51          
2025-04 | 89818.7   | 436400.48         | 164663.87            | -45.45         
2025-05 | 125526.49 | 561926.97         | 89818.7              | 39.76          
2025-06 | 117803.01 | 679729.98         | 125526.49            | -6.15          
2025-07 | 124594.54 | 804324.52         | 117803.01            | 5.77           
2025-08 | 101857.8  | 906182.32         | 124594.54            | -18.25         
2025-09 | 161280.79 | 1067463.11        | 101857.8             | 58.34          
2025-10 | 108698.17 | 1176161.28        | 161280.79            | -32.6          
2025-11 | 116124.79 | 1292286.07        | 108698.17            | 6.83           
2025-12 | 134365.25 | 1426651.32        | 116124.79            | 15.71          
(12 linha(s))
```

### Q14 — Quais clientes compraram acima da média (em receita) e quanto cada um representa do total?

*Demonstra: CTE, subquery escalar (média geral), filtro contra a média,*

```text
cliente           | segmento    | receita  | participacao_pct_receita_total | receita_media_clientes
------------------+-------------+----------+--------------------------------+-----------------------
Lucas Moreira     | Varejo      | 52765.66 | 3.7                            | 17833.14              
Isabela Carvalho  | Corporativo | 42737.82 | 3.0                            | 17833.14              
Sofia Cardoso     | Varejo      | 42386.08 | 2.97                           | 17833.14              
Olivia Gomes      | Atacado     | 40574.79 | 2.84                           | 17833.14              
Mariana Souza     | Corporativo | 37234.43 | 2.61                           | 17833.14              
Thiago Mendes     | Varejo      | 32510.3  | 2.28                           | 17833.14              
Ana Cardoso       | Atacado     | 32362.65 | 2.27                           | 17833.14              
Rodrigo Mendes    | Atacado     | 30716.25 | 2.15                           | 17833.14              
Daniela Correia   | Atacado     | 30638.0  | 2.15                           | 17833.14              
Eduardo Costa     | E-commerce  | 30227.56 | 2.12                           | 17833.14              
João Carvalho     | Atacado     | 29755.45 | 2.09                           | 17833.14              
Nicolas Carvalho  | Atacado     | 28901.13 | 2.03                           | 17833.14              
Patrícia Silva    | Atacado     | 28893.47 | 2.03                           | 17833.14              
Olivia Moreira    | Varejo      | 28222.38 | 1.98                           | 17833.14              
João Ferreira     | Varejo      | 28203.62 | 1.98                           | 17833.14              
Ana Souza         | Atacado     | 28027.2  | 1.96                           | 17833.14              
Nicolas Cardoso   | Atacado     | 27582.63 | 1.93                           | 17833.14              
Caio Teixeira     | Varejo      | 26791.68 | 1.88                           | 17833.14              
Paulo Carvalho    | Varejo      | 25303.48 | 1.77                           | 17833.14              
Rafaela Moreira   | Corporativo | 24690.42 | 1.73                           | 17833.14              
Diego Moreira     | Atacado     | 24125.4  | 1.69                           | 17833.14              
Patrícia Nunes    | Corporativo | 23996.7  | 1.68                           | 17833.14              
Vanessa Ribeiro   | Corporativo | 23541.49 | 1.65                           | 17833.14              
Isabela Cardoso   | Varejo      | 22296.23 | 1.56                           | 17833.14              
Yasmin Ribeiro    | Varejo      | 22122.72 | 1.55                           | 17833.14              
Daniela Mendes    | Varejo      | 21344.99 | 1.5                            | 17833.14              
Patrícia Carvalho | Varejo      | 21075.11 | 1.48                           | 17833.14              
Karen Mendes      | E-commerce  | 20947.41 | 1.47                           | 17833.14              
Tatiane Oliveira  | Corporativo | 20635.66 | 1.45                           | 17833.14              
Henrique Silva    | Atacado     | 19978.61 | 1.4                            | 17833.14              
Mariana Nunes     | Atacado     | 19073.82 | 1.34                           | 17833.14              
Nicolas Nunes     | Corporativo | 18759.76 | 1.31                           | 17833.14              
Eduardo Ribeiro   | Atacado     | 18736.07 | 1.31                           | 17833.14              
Felipe Ferreira   | Varejo      | 18679.89 | 1.31                           | 17833.14              
(34 linha(s))

================================================================================
OK: 14/14 queries executadas sem erro.
```
