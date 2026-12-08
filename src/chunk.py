"""Quebra o texto em pedaços (chunks) de ~800 caracteres com overlap de 100.

Equivalente a `src/chunk.ts` do projeto Node, função por função — compare
os dois arquivos lado a lado: é o mesmo algoritmo, só muda a sintaxe.
Na Etapa 2, troque por `RecursiveCharacterTextSplitter` do LangChain
e compare o resultado.
"""

import re

CHUNK_SIZE = 800
CHUNK_OVERLAP = 100


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    chunks: list[str] = []
    start = 0
    # re.sub faz o papel do .replace(/\s+/g, " ") do TypeScript.
    clean = re.sub(r"\s+", " ", text).strip()
    while start < len(clean):
        end = min(start + size, len(clean))
        if end < len(clean):
            last_space = clean.rfind(" ", start, end)
            if last_space > start:
                end = last_space
        chunks.append(clean[start:end].strip())
        if end >= len(clean):
            break
        start = max(0, end - overlap)
    return [c for c in chunks if c]
