"""Indexa os documentos de `docs/` no Postgres + pgvector.

Equivalente a `src/ingest.ts` do projeto Node.
Rode da raiz do projeto: `python -m src.ingest`
"""

import sys
from pathlib import Path

from .chunk import chunk_text
from .db import get_connection
from .ollama_client import embed, verificar_ollama

DOCS_DIR = Path("docs")


def main() -> None:
    # Primeiro confirma que o Ollama está no ar — antes de abrir o banco
    # e apagar a tabela. Sem isso, um ingest com o Ollama fora do ar
    # apagava todos os chunks e não indexava nada no lugar.
    verificar_ollama()

    files = [f for f in DOCS_DIR.iterdir() if f.suffix in (".txt", ".md")]
    if not files:
        print("Nenhum documento em docs/. Coloque .txt ou .md lá e rode de novo.")
        return

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Reindexação limpa: evita duplicar os mesmos chunks a cada rodada.
            cur.execute("DELETE FROM documents")

            total = 0
            for file in sorted(files):
                text = file.read_text(encoding="utf-8")
                chunks = chunk_text(text)
                for chunk in chunks:
                    embedding = embed(chunk)
                    # pgvector aceita o vetor como string "[0.1,0.2,...]".
                    cur.execute(
                        "INSERT INTO documents (source, content, embedding) "
                        "VALUES (%s, %s, %s)",
                        (file.name, chunk, f"[{','.join(map(str, embedding))}]"),
                    )
                    total += 1
                print(f"{file.name}: {len(chunks)} chunks indexados")
            conn.commit()
        print(f"Pronto: {total} chunks no banco.")
    finally:
        conn.close()


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:
        # Erro esperado e explicado (ex.: Ollama fora do ar): mostra a
        # mensagem e sai, sem o traceback gigante do Python.
        print(f"\n{e}\n", file=sys.stderr)
        sys.exit(1)
