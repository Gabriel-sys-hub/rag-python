"""Lê as variáveis de ambiente (do `.env`, se existir).

Equivalente a `src/config.ts` do projeto Node.
"""

import os

try:
    # python-dotenv é opcional: sem ele, usa só as variáveis do ambiente.
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # pragma: no cover - sem dotenv instalado
    pass

DATABASE_URL = os.environ.get("DATABASE_URL", "")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "nomic-embed-text")
CHAT_MODEL = os.environ.get("CHAT_MODEL", "llama3.1")
