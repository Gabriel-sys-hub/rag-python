# O que é RAG?

RAG (Retrieval-Augmented Generation) é uma técnica para fazer um modelo de
linguagem responder usando documentos específicos, em vez de depender só do
que ele aprendeu no treino.

O fluxo tem três passos:

1. Retrieve — a pergunta vira um embedding e o sistema busca os trechos
   mais parecidos num banco vetorial, como o pgvector no Postgres.
2. Augment — esses trechos são colocados dentro do prompt enviado ao modelo.
3. Generate — o modelo responde usando o contexto recebido, e não o
   documento inteiro.

## Por que não jogar o documento inteiro no prompt?

Porque o contexto do modelo é limitado, custa por token e o modelo se
perde no meio de textos longos. Buscar só os trechos relevantes é mais
barato, mais rápido e mais preciso.

## Onde o RAG quebra na prática

- Chunking: pedaços grandes demais diluem o assunto; pequenos demais
  perdem o contexto.
- Avaliação: sem perguntas de teste com resposta conhecida, não dá para
  saber se a busca está trazendo o trecho certo.
- Custo: cada pergunta gera embeddings e uma chamada ao modelo — em
  produção, isso precisa de cache, logs e limite de uso.
