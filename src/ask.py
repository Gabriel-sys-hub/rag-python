"""Responde uma pergunta usando os documentos indexados (RAG).

Equivalente a `src/ask.ts` do projeto Node.
Rode da raiz do projeto: `python -m src.ask "sua pergunta"`
"""

import sys

from .db import get_connection
from .ollama_client import chat, embed

TOP_K = 5

SYSTEM = (
    "Você responde perguntas usando SOMENTE o contexto abaixo.\n"
    "Se a resposta não estiver no contexto, diga que não encontrou a informação\n"
    "nos documentos — não invente. Responda em português."
)


def main() -> None:
    question = " ".join(sys.argv[1:]).strip()
    if not question:
        print('Uso: python -m src.ask "sua pergunta"')
        sys.exit(1)

    query_embedding = embed(question)
    vector = f"[{','.join(map(str, query_embedding))}]"

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # <=> é a distância de cosseno do pgvector: menor = mais parecido.
            cur.execute(
                "SELECT source, content, embedding <=> %s AS distance "
                "FROM documents ORDER BY distance ASC LIMIT %s",
                (vector, TOP_K),
            )
            rows = cur.fetchall()
    finally:
        conn.close()

    if not rows:
        print("Nenhum documento indexado ainda. Rode `python -m src.ingest` primeiro.")
        return

    context = "\n\n".join(f"[{source}] {content}" for source, content, _ in rows)
    answer = chat(SYSTEM, f"Contexto:\n{context}\n\nPergunta: {question}")

    print(f"\n{answer}\n")
    print("--- Fontes usadas (para conferir se o trecho era o certo) ---")
    for source, content, distance in rows:
        print(f"- {source} (distância {distance:.3f}): {content[:120]}...")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:
        # Erro esperado e explicado (ex.: Ollama fora do ar): mostra a
        # mensagem e sai, sem o traceback gigante do Python.
        print(f"\n{e}\n", file=sys.stderr)
        sys.exit(1)
