"""Cliente HTTP do Ollama: embeddings e chat.

Equivalente a `src/ollama.ts` do projeto Node. Usa só `urllib` da
biblioteca padrão — nenhuma dependência extra. Na Etapa 2, troque por
`OllamaEmbeddings` e `ChatOllama` do pacote `langchain-ollama`.
"""

import json
import urllib.error
import urllib.request

from .config import CHAT_MODEL, EMBED_MODEL, OLLAMA_URL


def _erro_ollama() -> RuntimeError:
    return RuntimeError(
        f"Ollama não está respondendo em {OLLAMA_URL}.\n"
        "Abra o Ollama pelo menu Iniciar ou rode `ollama serve` num terminal "
        "separado e tente de novo."
    )


def verificar_ollama() -> None:
    """Só confirma que o Ollama está no ar, antes de qualquer trabalho.

    Eu chamo isso no começo do ingest, antes de apagar a tabela: se o
    Ollama estiver fora do ar, eu paro antes de apagar os chunks que já
    estavam indexados.
    """
    try:
        with urllib.request.urlopen(f"{OLLAMA_URL}/api/tags", timeout=10) as resp:
            resp.read()
    except urllib.error.URLError:
        raise _erro_ollama() from None


def _post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"{OLLAMA_URL}{path}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        # 404 aqui quase sempre é modelo que ainda não foi baixado.
        if e.code == 404:
            model = payload.get("model", "")
            raise RuntimeError(
                f"O Ollama respondeu, mas não achou o modelo '{model}'.\n"
                f"Rode `ollama pull {model}` e tente de novo."
            ) from None
        raise RuntimeError(
            f"O Ollama respondeu com erro HTTP {e.code}. "
            "Veja o que aparece no terminal do `ollama serve`."
        ) from None
    except urllib.error.URLError:
        raise _erro_ollama() from None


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
