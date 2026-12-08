# Python para quem vem do TypeScript — cola rápida

Você já sabe programar; só falta o vocabulário. Cada linha abaixo aparece
de verdade neste projeto — procure onde ela está.

## O essencial

| TypeScript | Python | Onde aparece aqui |
|---|---|---|
| `const x = 800` | `x = 800` (sem `const`, sem `;`) | `chunk.py` |
| `string[]` / `number[]` | `list[str]` / `list[float]` | `chunk.py`, `ollama_client.py` |
| `text.replace(/\s+/g, " ")` | `re.sub(r"\s+", " ", text)` | `chunk.py` |
| `text.slice(start, end)` | `text[start:end]` | `chunk.py` |
| `text.lastIndexOf(" ", end)` | `text.rfind(" ", start, end)` | `chunk.py` |
| `arr.filter(Boolean)` | `[c for c in chunks if c]` (list comprehension) | `chunk.py` |
| `` `[${a.join(",")}]` `` | `f"[{','.join(map(str, a))}]"` (f-string) | `ingest.py`, `ask.py` |
| `JSON.stringify(obj)` | `json.dumps(obj)` | `ollama_client.py` |
| `await fetch(url, {...})` | `urllib.request.urlopen(req)` (síncrono, sem `await`) | `ollama_client.py` |
| `process.argv.slice(2)` | `sys.argv[1:]` | `ask.py` |
| `try { } catch { }` | `try: ... except ...:` | `config.py`, `ingest.py` |
| `import ... from "./x.js"` | `from .x import y` (import relativo, com `.`) | todos os `src/*.py` |
| `if (x) { }` | `if x:` (dois-pontos + indentação, sem chaves) | todos |
| `// comentário` | `# comentário` | todos |

## As 5 coisas que mais confundem quem vem do TS

1. **Indentação é sintaxe.** Não tem `{ }`: o bloco é definido pelos
   espaços. Use 4 espaços, sempre.
2. **Nada de `;` nem de tipos obrigatórios.** `list[str]` é só uma dica —
   o Python não reclama se você passar outra coisa.
3. **Tudo é síncrono por padrão.** Não tem `async/await` aqui: o
   `urlopen` trava até responder, igual ao `fetch` com `await` — só que
   sem escrever `await`. (Quando for para FastAPI, aí sim aparece `async`.)
4. **`None` é o `null`, `True`/`False` têm maiúscula** e `and`/`or`/`not`
   substituem `&&`/`||`/`!`.
5. **Módulos rodam com `-m`.** `python -m src.ask "..."` é o equivalente
   a `npm run ask -- "..."`. O `if __name__ == "__main__":` no fim de
   cada arquivo é o "ponto de entrada" — igual ao `await main()` solto
   no fim dos arquivos `.ts`.

## Exercícios (15 min cada, depois que rodar)

1. Em `chunk.py`, troque `CHUNK_SIZE` para 500 e reindexe. A pergunta 4
   das perguntas de teste melhorou ou piorou? Anote.
2. Em `ask.py`, troque `TOP_K` de 5 para 8. Alguma resposta ganhou um
   trecho que faltava antes?
3. Em `ollama_client.py`, faça `chat()` imprimir quantos caracteres tinha
   o contexto enviado — é o primeiro passo para entender custo por token.
4. **Bônus (FastAPI, o que a Jump pede):** crie `api.py` com um endpoint
   `POST /ask` que chama a mesma lógica de `ask.py` e devolve
   `{"answer": ..., "sources": [...]}`. Rode com
   `uvicorn api:app --reload` e teste com `curl`.
