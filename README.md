# Projeto RAG Python — o mesmo RAG do Node, agora em Python

O seu projeto RAG em TypeScript já existe
([Projeto-RAG-Starter](../Projeto-RAG-Starter/README.md)). Este aqui é o
**mesmo projeto, portado para Python** — mesmo banco, mesma tabela, mesmos
documentos, mesmas 5 perguntas de teste. Você não aprende um conceito novo:
aprende Python fazendo uma coisa que você já entende.

Por que Python, por que hoje: na rodada de candidaturas de **8/dez/2026**
(7 enviadas), o requisito que mais apareceu faltando foi **Python** — na
frente de Go, LangChain/agentes em produção e inglês fluente. Jump pede
Python avançado (FastAPI/NLP/LLMs) e a Objective pede Python com
bibliotecas de IA. Python é a língua das vagas de IA; este projeto é o
atalho para você poder dizer, com honestidade, que já constrói em Python.

**Sem custo de API:** tudo roda local com Ollama, igual ao projeto Node.

## O que ele faz

1. `python -m src.ingest` — lê os arquivos em `docs/`, quebra em pedaços
   (chunks), gera embeddings com o Ollama e guarda no Postgres + pgvector.
2. `python -m src.ask "sua pergunta"` — transforma a pergunta em embedding,
   busca os 5 trechos mais parecidos no banco, manda só esses trechos
   para o modelo e responde citando as fontes.

## Pré-requisitos

- Python 3.12+ (só a biblioteca padrão + 2 pacotes, ver `requirements.txt`)
- PostgreSQL com a extensão `pgvector` — **o mesmo banco do projeto Node**.
  Se você já rodou o `schema.sql` de lá, não precisa rodar de novo: a
  tabela `documents` é a mesma e os dois projetos leem e escrevem nela.
- Ollama rodando (`ollama serve`) com os mesmos dois modelos do projeto Node:
  - embeddings: `nomic-embed-text` (768 dimensões)
  - chat: `llama3.1` (ou o modelo que você já usa — troque no `.env`)

## Começo rápido (hoje, ~1h)

```bash
cd Projeto-RAG-Python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # ajuste DATABASE_URL e os modelos, se preciso
# psql "$DATABASE_URL" -f schema.sql   # só se ainda não rodou no projeto Node
python -m src.ingest        # indexa os documentos de exemplo em docs/
python -m src.ask "o que é RAG?"
```

## Estrutura — espelho do projeto Node

| Arquivo Python | Equivalente TypeScript | Papel |
|---|---|---|
| `src/chunk.py` | `src/chunk.ts` | Quebra o texto em pedaços de ~800 caracteres com overlap de 100. |
| `src/ollama_client.py` | `src/ollama.ts` | Cliente HTTP do Ollama: embeddings e chat (só `urllib`, sem dependência extra). |
| `src/db.py` | `src/db.ts` | Conexão com o Postgres (`psycopg`, o driver atual — psycopg3). |
| `src/config.py` | `src/config.ts` | Lê `.env` (`DATABASE_URL`, modelos, URL do Ollama). |
| `src/ingest.py` | `src/ingest.ts` | Lê `docs/`, faz chunking, embeddings e insere no banco. |
| `src/ask.py` | `src/ask.ts` | Busca os trechos, monta o prompt e pergunta ao modelo. |
| `schema.sql` | `schema.sql` | A mesma tabela `documents` — compartilhada com o projeto Node. |

## Plano de hoje (sugestão, ~3h)

- **Manhã — portar na unha (1h):** leia cada `.ts` e escreva o `.py`
  correspondente sem olhar o meu primeiro. Compare depois com os arquivos
  aqui: onde você travou é exatamente o que precisa aprender.
- **Tarde — rodar e avaliar (1h):** `ingest` + as 5 perguntas de
  `docs/perguntas-de-teste.md`. Anote: a resposta usou o trecho certo?
  Inventou algo? Faltou trecho? É a mesma avaliação do projeto Node.
- **Noite — Etapa 2, LangChain em Python (1h):** troque o chunking e a
  busca por LangChain (ver abaixo). É o que BIP, Verity, Framework e
  Objective pedem — e agora em Python, não só em TS.

## Etapa 2 — virar LangChain em Python

Cuidado com tutoriais antigos: a classe `PGVector` de
`langchain_community` está depreciada e o pacote `langchain-community`
foi descontinuado em 2026. O caminho atual é `langchain-postgres`
(`PGVectorStore` + `PGEngine`) e `langchain-ollama`. Versões conferidas
em set/2026: LangChain 1.x, `langchain-postgres` 0.0.17,
`langchain-ollama` 1.1.0. Fixe o que instalar com `pip freeze`.

```bash
pip install langchain langchain-ollama langchain-postgres "psycopg[binary]"
```

Troque, um de cada vez: (1) o chunking por
`RecursiveCharacterTextSplitter`; (2) a busca em SQL por `PGVectorStore`;
(3) a chamada de chat por `ChatOllama`. Rode `python -m src.ask` depois
de cada troca — se quebrar, você sabe exatamente o que mudou.

Depois disso, o próximo passo natural é o que a Jump pede: expor o mesmo
RAG como API com **FastAPI** (`pip install fastapi uvicorn`, um endpoint
`POST /ask`). Um endpoint só já vira história de entrevista.

## Como avaliar (o que as vagas chamam de "RAG em produção")

Depois de cada pergunta, o `ask` mostra os trechos recuperados.
Pergunte a si mesmo, para as 5 perguntas de teste:

- A resposta usou o trecho certo? (se não, o problema é o chunking ou a busca)
- A resposta inventou algo fora dos trechos? (alucinação — o prompt pede
  para responder só com o contexto)
- Algum trecho relevante ficou de fora? (aumente o top-k de 5 para 8 e compare)

## Como falar disso na entrevista (sem inventar)

> "Ainda não trabalhei com RAG em produção, mas construí o mesmo projeto
> de RAG em Node/TypeScript e em Python, com pgvector e Ollama local, e
> sei onde ele quebra: chunking, avaliação e custo. Meu forte é
> Node.js/TypeScript e React; Python é minha segunda linguagem para IA,
> e estou migrando meu repertório de agentes e LLMs para ela."

## Vagas que este projeto serve

Jump (Python avançado, FastAPI, RAG/embeddings), Objective (Python com
bibliotecas de IA, LangChain/agentes, portfólio GitHub), BIP Júnior,
Verity e Framework Digital (RAG em produção + LangChain — agora também
em Python, que é como essas vagas esperam ver).
