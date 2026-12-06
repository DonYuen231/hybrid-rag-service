# hybrid-rag-service

A retrieval-augmented generation (RAG) service that answers questions over a news corpus with cited sources. It combines Postgres full-text search and pgvector, reranks results, rewrites queries, and caches them. Every part of it is scored against human-labeled data.

Status: Milestone 1 (setup). No retrieval yet.

## Run it

Requires Docker and [uv](https://docs.astral.sh/uv/).

```
cp .env.example .env        # then change the password
docker compose up --build --wait
curl http://127.0.0.1:8000/ready
```

Jaeger UI: http://127.0.0.1:16686

## Develop

```
uv sync
uv run ruff check
uv run python -m pyright
uv run pytest
```

## Docs

- [Decision records](docs/decisions/)
