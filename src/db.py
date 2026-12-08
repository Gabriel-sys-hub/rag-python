"""Conexão com o Postgres (psycopg3).

Equivalente a `src/db.ts` do projeto Node. `psycopg` (versão 3) é o
driver atual — não use `psycopg2`, que é a geração antiga e não funciona
com o `PGVectorStore` do `langchain-postgres` na Etapa 2.
"""

import psycopg

from .config import DATABASE_URL


def get_connection():
    """Abre uma conexão nova. Falha rápido se o banco não responder."""
    if not DATABASE_URL:
        raise RuntimeError(
            "DATABASE_URL não definida. Copie .env.example para .env e ajuste."
        )
    return psycopg.connect(DATABASE_URL, connect_timeout=5)
