"""Cliente HTTP do Ollama: embeddings e chat.

Equivalente a `src/ollama.ts` do projeto Node. Usa só `urllib` da
biblioteca padrão — nenhuma dependência extra. Na Etapa 2, troque por
`OllamaEmbeddings` e `ChatOllama` do pacote `langchain-ollama`.
"""

import json
import urllib.request

from .config import CHAT_MODEL, EMBED_MODEL, OLLAMA_URL


def _post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"{OLLAMA_URL}{path}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def embed(text: str) -> list[float]:
    """Gera o embedding de um texto com o modelo local do Ollama."""
    data = _post("/api/embeddings", {"model": EMBED_MODEL, "prompt": text})
    return data["embedding"]


def chat(system: str, user: str) -> str:
    """Pergunta ao modelo de chat, sem streaming."""
    data = _post(
        "/api/chat",
        {
            "model": CHAT_MODEL,
            "stream": False,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        },
    )
    return data["message"]["content"]
