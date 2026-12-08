# rag-python

RAG em Python: indexo documentos, busco os trechos relevantes e respondo perguntas citando as fontes. Tudo local, sem custo de API — Ollama + Postgres com pgvector.

Eu já tinha esse mesmo projeto em Node/TypeScript. Fiz a versão em Python para aprender a linguagem construindo algo que eu já entendia, em vez de começar do zero com exercícios soltos. Os dois projetos compartilham o mesmo banco, a mesma tabela e os mesmos documentos de exemplo.

## O que ele faz

```bash
python -m src.ingest                  # indexa os documentos de docs/
python -m src.ask "o que é RAG?"      # responde usando só os trechos encontrados
```

1. `ingest` lê os arquivos em `docs/`, quebra em pedaços (chunks), gera embeddings com o Ollama e guarda no Postgres + pgvector.
2. `ask` transforma a pergunta em embedding, busca os 5 trechos mais parecidos no banco, manda só esses trechos para o modelo e responde citando as fontes.

## Por que RAG, e não o documento inteiro no prompt?

Porque o contexto do modelo é limitado, custa por token e o modelo se perde no meio de textos longos. Buscar só os trechos relevantes é mais barato, mais rápido e mais preciso.

## Pré-requisitos

- Python 3.12+ (só a biblioteca padrão + 2 pacotes, ver `requirements.txt`)
- PostgreSQL com a extensão `pgvector`
- Ollama rodando (`ollama serve`) com dois modelos:
  - embeddings: `nomic-embed-text` (768 dimensões)
  - chat: `llama3.1` (ou outro — dá para trocar no `.env`)

## Começo rápido

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # ajuste DATABASE_URL e os modelos, se necessário
psql "$DATABASE_URL" -f schema.sql
python -m src.ingest        # indexa os documentos de exemplo em docs/
python -m src.ask "o que é RAG?"
```

## Como funciona, arquivo por arquivo

| Arquivo | Papel |
|---|---|
| `src/chunk.py` | Quebra o texto em pedaços de ~800 caracteres, com overlap de 100 e corte no último espaço, para não partir uma palavra no meio. |
| `src/ollama_client.py` | Cliente HTTP do Ollama: embeddings e chat, só com `urllib` da biblioteca padrão. |
| `src/db.py` | Conexão com o Postgres (`psycopg`, versão 3). |
| `src/config.py` | Lê o `.env` (`DATABASE_URL`, modelos, URL do Ollama). |
| `src/ingest.py` | Lê `docs/`, faz chunking, gera os embeddings e insere no banco. Apaga a tabela antes, para não duplicar os registros a cada rodada. |
| `src/ask.py` | Busca os trechos com distância de cosseno (`<=>` do pgvector), monta o prompt e pergunta ao modelo. O prompt pede para responder **somente** com o contexto — se não estiver lá, ele diz que não encontrou, em vez de inventar. |
| `schema.sql` | A tabela `documents` (id, source, content, embedding) e o índice HNSW para a busca por similaridade. |

## Como eu avalio se está funcionando

Depois de cada pergunta, o `ask` mostra os trechos recuperados. Eu confiro:

- A resposta usou o trecho certo? (se não, o problema é o chunking ou a busca)
- A resposta inventou algo fora dos trechos? (alucinação)
- Algum trecho relevante ficou de fora? (aumento o top-k de 5 para 8 e comparo)

Tem 5 perguntas de teste em `docs/perguntas-de-teste.md` para rodar sempre que eu mudar alguma coisa.

## Onde isso quebra na prática

- **Chunking:** pedaços grandes demais diluem o assunto; pequenos demais perdem o contexto.
- **Avaliação:** sem perguntas com resposta conhecida, não dá pra saber se a busca está trazendo o trecho certo.
- **Custo:** cada pergunta gera embeddings e uma chamada ao modelo — em produção, isso precisa de cache, logs e limite de uso.

## Próximos passos

- [ ] Trocar o chunking e a busca por LangChain (`langchain-postgres` + `langchain-ollama` — o `langchain-community` está descontinuado, então o caminho atual é esse)
- [ ] Expor o RAG como API com FastAPI (`POST /ask`)
- [ ] Adicionar avaliação automática das respostas

## Stack

Python · PostgreSQL · pgvector · Ollama · TypeScript (versão original do projeto)
