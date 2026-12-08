-- A MESMA tabela do projeto Node. Se você já rodou o schema.sql de lá,
-- não precisa rodar de novo — os dois projetos compartilham a tabela.
-- Rode com:
--   psql "$DATABASE_URL" -f schema.sql
create extension if not exists vector;

create table if not exists documents (
  id bigserial primary key,
  source text not null,
  content text not null,
  embedding vector(768) not null
);

-- Busca aproximada por similaridade de cosseno (operador <=>)
create index if not exists documents_embedding_idx
  on documents using hnsw (embedding vector_cosine_ops);
