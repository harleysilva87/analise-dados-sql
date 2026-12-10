"""
Executa todas as queries de queries.sql contra base.db e imprime os resultados.

Também serve como validador: se alguma query falhar, o script interrompe com
erro e mostra qual query falhou. Saída com código 0 = todas rodaram sem erro.

Uso:
    python3 gerar_base.py            # (re)cria a base, se necessário
    python3 executar_queries.py      # executa as 14 queries e mostra resultados
"""

import re
import sqlite3
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "base.db"
SQL_PATH = BASE_DIR / "queries.sql"


def extrair_queries(texto: str) -> list[tuple[str, str]]:
    """Divide o arquivo .sql em (titulo, sql) usando os marcadores '-- QNN'."""
    # Remove o cabeçalho até o primeiro marcador de query.
    partes = re.split(r"(?m)^-- (Q\d+ — .+)$", texto)
    # partes = [preâmbulo, título1, corpo1, título2, corpo2, ...]
    queries = []
    for i in range(1, len(partes) - 1, 2):
        titulo = partes[i].strip()
        corpo = partes[i + 1]
        # Remove linhas de comentário e fica só com o SELECT...;
        linhas_sql = [
            linha for linha in corpo.splitlines()
            if not linha.strip().startswith("--")
        ]
        sql = "\n".join(linhas_sql).strip().rstrip(";").strip()
        if sql:
            queries.append((titulo, sql))
    return queries


def main() -> int:
    if not DB_PATH.exists():
        print(f"ERRO: banco não encontrado: {DB_PATH}")
        print("Rode primeiro: python3 gerar_base.py")
        return 1
    if not SQL_PATH.exists():
        print(f"ERRO: arquivo de queries não encontrado: {SQL_PATH}")
        return 1

    queries = extrair_queries(SQL_PATH.read_text(encoding="utf-8"))
    print(f"Arquivo: {SQL_PATH.name} — {len(queries)} queries encontradas")
    print(f"Banco:   {DB_PATH.name}")
    print("=" * 80)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    ok = 0
    for titulo, sql in queries:
        print(f"\n### {titulo}")
        try:
            cur.execute(sql)
        except sqlite3.Error as exc:
            print(f"ERRO ao executar {titulo}: {exc}")
            conn.close()
            return 1
        colunas = [d[0] for d in cur.description]
        linhas = cur.fetchall()
        # Largura de cada coluna = maior entre nome e valores.
        larguras = [len(c) for c in colunas]
        for linha in linhas:
            for j, valor in enumerate(linha):
                larguras[j] = max(larguras[j], len(str(valor)) if valor is not None else 4)
        separador = "-+-".join("-" * w for w in larguras)
        print(" | ".join(c.ljust(larguras[j]) for j, c in enumerate(colunas)))
        print(separador)
        for linha in linhas:
            print(" | ".join(
                (str(v) if v is not None else "NULL").ljust(larguras[j])
                for j, v in enumerate(linha)
            ))
        print(f"({len(linhas)} linha(s))")
        ok += 1

    conn.close()
    print("\n" + "=" * 80)
    print(f"OK: {ok}/{len(queries)} queries executadas sem erro.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
