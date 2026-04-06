# RAG API

RAG pipeline API — upload PDFs, extract text via Mistral OCR, generate keypoints via OpenAI-compatible LLM, store in ChromaDB for semantic search.

## Setup

```bash
# Start infrastructure (Postgres + Redis)
docker compose -f docker-compose.dev.yml up -d

# Install dependencies
cd apps/rag-api && uv sync

# Run migrations
uv run alembic upgrade head
```

## Running

```bash
# API server
make rag:dev

# Celery worker
make rag:worker
```

API runs on `http://localhost:8002`

## API Endpoints

### Documents

| Method   | Endpoint                      | Description              |
|----------|-------------------------------|--------------------------|
| `POST`   | `/api/documents/`             | Upload a PDF document    |
| `GET`    | `/api/documents/`             | List all documents       |
| `GET`    | `/api/documents/{document_id}`| Get document with pages  |
| `DELETE` | `/api/documents/{document_id}`| Delete document          |

### Pages

| Method | Endpoint       | Description     |
|--------|----------------|-----------------|
| `GET`  | `/api/pages/`  | Get a page      |

Query params: `doc_id` (string), `page_number` (int)

### Search

| Method | Endpoint       | Description                |
|--------|----------------|----------------------------|
| `GET`  | `/api/search/` | Search documents via query |

Query params: `q` (string), `top_k` (int, default 5)

### Frontend

| Method | Endpoint                       | Description         |
|--------|--------------------------------|---------------------|
| `GET`  | `/`                            | Home (documents)    |
| `GET`  | `/documents`                   | Documents list      |
| `GET`  | `/documents/{document_id}`     | Document detail     |
| `GET`  | `/upload`                      | Upload page         |
| `GET`  | `/search`                      | Search page         |

## Environment Variables

See `.env.example` in the repo root.

| Variable              | Description                          |
|-----------------------|--------------------------------------|
| `MISTRAL_API_KEY`     | Mistral API key for OCR              |
| `OPENAI_API_BASE_URL` | OpenAI-compatible API base URL       |
| `OPENAI_API_KEY`      | OpenAI-compatible API key            |
| `OPENAI_MODEL`        | Model name for keypoint extraction   |
| `DATABASE_URL`        | PostgreSQL connection string         |
| `REDIS_URL`           | Redis connection string              |
