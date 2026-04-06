# Agent RAG

Demo project for **AI-Enabled Python Web Dev** — Devscale Indonesia.

A full-stack RAG (Retrieval-Augmented Generation) application with an AI agent that can search and retrieve documents to answer questions.

## Architecture

| App | Description | Port |
| --- | --- | --- |
| `rag-api` | FastAPI backend for document ingestion, embedding, and search | 8002 |
| `agent-api` | FastAPI agent powered by OpenAI Agents SDK + LiteLLM with RAG tools | 8001 |
| `agent-web` | React/Vite chat UI with streaming and tool call display | 5173 |

## Prerequisites

- Python 3.13+
- Node.js 20+
- [uv](https://docs.astral.sh/uv/)
- [pnpm](https://pnpm.io/) 9+
- [moon](https://moonrepo.dev/) (task runner)
- Docker & Docker Compose

## Setup

1. **Clone and install dependencies**

```bash
uv sync --all-packages
pnpm install
```

2. **Start infrastructure** (PostgreSQL, Redis)

```bash
docker compose -f docker-compose.dev.yml up -d
```

3. **Configure environment variables**

```bash
cp .env.example .env
# Fill in your API keys
```

## Development

Run all apps concurrently:

```bash
pnpm dev
```

Or run individually:

```bash
moon run rag-api:dev      # RAG API on :8002
moon run agent-api:dev    # Agent API on :8001
moon run agent-web:dev    # Web UI on :5173
```

The RAG API also needs a Celery worker for document processing:

```bash
cd apps/rag-api && uv run celery -A src.lib.celery worker --loglevel=info --pool=solo
```
