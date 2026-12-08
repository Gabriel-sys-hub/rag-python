# Perguntas de teste (avaliação simples)

As mesmas 5 perguntas do projeto Node — a resposta tem que ser a mesma,
só muda a linguagem. Para cada uma, anote: a resposta usou o trecho
certo? Inventou algo? Faltou trecho?

1. O que é RAG?
2. Quais são os três passos do fluxo de RAG?
3. Por que não jogar o documento inteiro no prompt?
4. O que é chunking e onde ele quebra?
5. O que preciso avaliar para saber se a busca está funcionando?

Exemplo:

```bash
python -m src.ask "o que é RAG?"
python -m src.ask "por que não jogar o documento inteiro no prompt?"
```

Se a resposta da pergunta 4 vier fraca, experimente mudar o tamanho do
chunk em `src/chunk.py` (de 800 para 500, por exemplo), rode o ingest
de novo e compare — esse é o experimento que vale contar na entrevista.

**Teste extra, só do Python:** rode a mesma pergunta nos dois projetos
(`npm run ask` no Node e `python -m src.ask` aqui) e compare as fontes
mostradas. Se os trechos recuperados forem diferentes, o bug está no
seu port — e achar ele é o melhor treino de Python do dia.
