"""
Gera a base de dados SIMULADA do projeto analise-dados-sql.

Tema: vendas de uma empresa fictícia ("Varejo Horizonte", empresa inventada).
Todos os dados são fictícios, gerados com seed fixo (42) para reprodutibilidade.
NÃO são dados reais de nenhuma empresa (EMS, 3M, Bosch ou qualquer outra).

Tabelas:
    clientes       — clientes fictícios (nome, cidade/UF, segmento, cadastro)
    produtos       — catálogo fictício (categoria, preço e custo unitário)
    pedidos        — cabeçalho do pedido (cliente, data, canal, status)
    itens_pedido   — linhas do pedido (produto, quantidade, preço, desconto)

Uso:
    python3 gerar_base.py
    # cria (ou recria) base.db no mesmo diretório
"""

import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

SEED = 42
DB_PATH = Path(__file__).resolve().parent / "base.db"

# ---------------------------------------------------------------------------
# Listas de valores fictícios
# ---------------------------------------------------------------------------

PRIMEIROS_NOMES = [
    "Ana", "Bruno", "Carla", "Diego", "Eduarda", "Felipe", "Gabriela",
    "Henrique", "Isabela", "João", "Karen", "Lucas", "Mariana", "Nicolas",
    "Olivia", "Paulo", "Rafaela", "Rodrigo", "Sofia", "Thiago",
    "Vanessa", "William", "Yasmin", "André", "Beatriz", "Caio",
    "Daniela", "Eduardo", "Fernanda", "Gustavo", "Helena", "Igor",
    "Juliana", "Leonardo", "Patrícia", "Ricardo", "Tatiane", "Vinícius",
]

SOBRENOMES = [
    "Silva", "Santos", "Oliveira", "Souza", "Costa", "Ferreira", "Ribeiro",
    "Almeida", "Carvalho", "Gomes", "Martins", "Rocha", "Dias", "Nunes",
    "Mendes", "Freitas", "Cardoso", "Teixeira", "Moreira", "Correia",
]

CIDADES_UF = [
    ("Campinas", "SP"), ("São Paulo", "SP"), ("Hortolândia", "SP"),
    ("Sorocaba", "SP"), ("Ribeirão Preto", "SP"), ("Santos", "SP"),
    ("Belo Horizonte", "MG"), ("Uberlândia", "MG"), ("Curitiba", "PR"),
    ("Londrina", "PR"), ("Porto Alegre", "RS"), ("Florianópolis", "SC"),
    ("Rio de Janeiro", "RJ"), ("Salvador", "BA"), ("Fortaleza", "CE"),
    ("Recife", "PE"), ("Goiânia", "GO"), ("Brasília", "DF"),
]

SEGMENTOS = ["Varejo", "Atacado", "E-commerce", "Corporativo"]

# (nome, categoria, preço base, custo base)
PRODUTOS_BASE = [
    ("Notebook Pro 14\"", "Eletrônicos", 3499.00, 2400.00),
    ("Smartphone X20", "Eletrônicos", 2199.00, 1500.00),
    ("Monitor LED 27\"", "Eletrônicos", 1199.00, 780.00),
    ("Teclado Mecânico RGB", "Eletrônicos", 349.00, 190.00),
    ("Mouse Sem Fio", "Eletrônicos", 129.00, 62.00),
    ("Fone Bluetooth", "Eletrônicos", 249.00, 120.00),
    ("Webcam Full HD", "Eletrônicos", 299.00, 150.00),
    ("Impressora Multifuncional", "Eletrônicos", 899.00, 560.00),
    ("Cadeira Ergonômica", "Móveis", 1299.00, 720.00),
    ("Mesa de Escritório", "Móveis", 899.00, 480.00),
    ("Estante 5 Prateleiras", "Móveis", 549.00, 290.00),
    ("Sofá 3 Lugares", "Móveis", 2199.00, 1250.00),
    ("Luminária de Mesa LED", "Móveis", 189.00, 95.00),
    ("Aspirador Robô", "Eletrodomésticos", 1799.00, 1050.00),
    ("Air Fryer 5L", "Eletrodomésticos", 499.00, 280.00),
    ("Liquidificador Pro", "Eletrodomésticos", 329.00, 170.00),
    ("Cafeteira Espresso", "Eletrodomésticos", 749.00, 420.00),
    ("Ventilador Turbo", "Eletrodomésticos", 259.00, 130.00),
    ("Geladeira Frost Free", "Eletrodomésticos", 3299.00, 2100.00),
    ("Camiseta Algodão", "Vestuário", 79.00, 32.00),
    ("Calça Jeans Slim", "Vestuário", 199.00, 85.00),
    ("Tênis Running", "Vestuário", 399.00, 190.00),
    ("Jaqueta Corta-Vento", "Vestuário", 299.00, 140.00),
    ("Mochila Urban 20L", "Vestuário", 249.00, 110.00),
    ("Bola de Futebol", "Esporte e Lazer", 119.00, 55.00),
    ("Bicicleta Aro 29", "Esporte e Lazer", 1899.00, 1100.00),
    ("Kit Halteres 10kg", "Esporte e Lazer", 299.00, 150.00),
    ("Tapete de Yoga", "Esporte e Lazer", 99.00, 42.00),
    ("Livro: SQL na Prática", "Livros", 89.00, 40.00),
    ("Livro: Python para Dados", "Livros", 99.00, 45.00),
]

CANAIS = ["Online", "Loja Física", "Representante"]
STATUS = ["Concluído", "Concluído", "Concluído", "Concluído", "Cancelado", "Pendente"]

# Período: 12 meses completos de 2025 (jan a dez/2025)
DATA_INICIO = date(2025, 1, 1)
DATA_FIM = date(2025, 12, 31)


def main() -> None:
    rng = random.Random(SEED)

    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # ------------------------------------------------------------------
    # DDL
    # ------------------------------------------------------------------
    cur.executescript(
        """
        CREATE TABLE clientes (
            id              INTEGER PRIMARY KEY,
            nome            TEXT NOT NULL,
            cidade          TEXT NOT NULL,
            estado          TEXT NOT NULL,
            segmento        TEXT NOT NULL,
            data_cadastro   DATE NOT NULL
        );

        CREATE TABLE produtos (
            id              INTEGER PRIMARY KEY,
            nome            TEXT NOT NULL,
            categoria       TEXT NOT NULL,
            preco_unitario  REAL NOT NULL,
            custo_unitario  REAL NOT NULL
        );

        CREATE TABLE pedidos (
            id              INTEGER PRIMARY KEY,
            cliente_id      INTEGER NOT NULL REFERENCES clientes(id),
            data_pedido     DATE NOT NULL,
            canal           TEXT NOT NULL,
            status          TEXT NOT NULL
        );

        CREATE TABLE itens_pedido (
            id              INTEGER PRIMARY KEY,
            pedido_id       INTEGER NOT NULL REFERENCES pedidos(id),
            produto_id      INTEGER NOT NULL REFERENCES produtos(id),
            quantidade      INTEGER NOT NULL,
            preco_unitario  REAL NOT NULL,
            desconto_pct    REAL NOT NULL DEFAULT 0
        );

        CREATE INDEX idx_pedidos_cliente ON pedidos(cliente_id);
        CREATE INDEX idx_pedidos_data ON pedidos(data_pedido);
        CREATE INDEX idx_itens_pedido ON itens_pedido(pedido_id);
        CREATE INDEX idx_itens_produto ON itens_pedido(produto_id);
        """
    )

    # ------------------------------------------------------------------
    # Clientes (80)
    # ------------------------------------------------------------------
    nomes_usados = set()
    clientes = []
    for i in range(1, 81):
        while True:
            nome = f"{rng.choice(PRIMEIROS_NOMES)} {rng.choice(SOBRENOMES)}"
            if nome not in nomes_usados:
                nomes_usados.add(nome)
                break
        cidade, estado = rng.choice(CIDADES_UF)
        segmento = rng.choice(SEGMENTOS)
        # cadastro entre jan/2024 e dez/2025
        cadastro = DATA_INICIO - timedelta(days=rng.randint(0, 365)) + timedelta(
            days=rng.randint(0, 364)
        )
        clientes.append((i, nome, cidade, estado, segmento, cadastro.isoformat()))
    cur.executemany("INSERT INTO clientes VALUES (?, ?, ?, ?, ?, ?)", clientes)

    # ------------------------------------------------------------------
    # Produtos (30)
    # ------------------------------------------------------------------
    produtos = []
    for i, (nome, categoria, preco, custo) in enumerate(PRODUTOS_BASE, start=1):
        # pequena variação de preço em torno do base, para não ficar tudo igual
        preco_var = round(preco * rng.uniform(0.95, 1.05), 2)
        produtos.append((i, nome, categoria, preco_var, custo))
    cur.executemany("INSERT INTO produtos VALUES (?, ?, ?, ?, ?)", produtos)
    preco_por_produto = {p[0]: p[3] for p in produtos}

    # ------------------------------------------------------------------
    # Pedidos + itens (12 meses, ~900 pedidos)
    # ------------------------------------------------------------------
    n_dias = (DATA_FIM - DATA_INICIO).days + 1
    pedidos = []
    itens = []
    item_id = 1
    pedido_id = 1

    for _ in range(900):
        cliente_id = rng.randint(1, 80)
        # sazonalidade leve: novembro/dezembro vendem mais
        dia_offset = rng.randint(0, n_dias - 1)
        data_pedido = DATA_INICIO + timedelta(days=dia_offset)
        if data_pedido.month in (11, 12) and rng.random() < 0.35:
            # reforço de fim de ano: duplica a chance mantendo a data
            pass
        canal = rng.choice(CANAIS)
        status = rng.choice(STATUS)
        pedidos.append((pedido_id, cliente_id, data_pedido.isoformat(), canal, status))

        # 1 a 3 itens por pedido
        n_itens = rng.choices([1, 2, 3], weights=[55, 30, 15])[0]
        produtos_pedido = rng.sample(range(1, 31), k=n_itens)
        for produto_id in produtos_pedido:
            quantidade = rng.choices([1, 2, 3, 4, 5], weights=[55, 22, 12, 7, 4])[0]
            desconto = rng.choices([0, 5, 10, 15], weights=[70, 15, 10, 5])[0]
            itens.append(
                (
                    item_id,
                    pedido_id,
                    produto_id,
                    quantidade,
                    preco_por_produto[produto_id],
                    float(desconto),
                )
            )
            item_id += 1
        pedido_id += 1

    cur.executemany("INSERT INTO pedidos VALUES (?, ?, ?, ?, ?)", pedidos)
    cur.executemany("INSERT INTO itens_pedido VALUES (?, ?, ?, ?, ?, ?)", itens)

    conn.commit()

    # ------------------------------------------------------------------
    # Resumo
    # ------------------------------------------------------------------
    resumo = cur.execute(
        """
        SELECT
            (SELECT COUNT(*) FROM clientes)      AS clientes,
            (SELECT COUNT(*) FROM produtos)      AS produtos,
            (SELECT COUNT(*) FROM pedidos)       AS pedidos,
            (SELECT COUNT(*) FROM itens_pedido)  AS itens,
            (SELECT MIN(data_pedido) FROM pedidos) AS primeira_data,
            (SELECT MAX(data_pedido) FROM pedidos) AS ultima_data,
            (SELECT ROUND(SUM(quantidade * preco_unitario * (1 - desconto_pct / 100.0)), 2)
               FROM itens_pedido i JOIN pedidos p ON p.id = i.pedido_id
              WHERE p.status = 'Concluído')     AS receita_concluida
        """
    ).fetchone()
    conn.close()

    print(f"Base gerada: {DB_PATH}")
    print(f"  clientes:          {resumo[0]}")
    print(f"  produtos:          {resumo[1]}")
    print(f"  pedidos:           {resumo[2]}")
    print(f"  itens_pedido:      {resumo[3]}")
    print(f"  período:           {resumo[4]} a {resumo[5]}")
    print(f"  receita concluída: R$ {resumo[6]:,.2f}")


if __name__ == "__main__":
    main()
