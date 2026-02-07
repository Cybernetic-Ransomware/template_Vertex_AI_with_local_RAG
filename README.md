# Vertex AI + Qdrant Examples

![Python](https://img.shields.io/badge/python-3.14.2-3776AB?style=for-the-badge&logo=python&logoColor=white)
![VertexAI](https://img.shields.io/badge/Vertex%20AI-1A73E8?style=for-the-badge&logo=googlecloud&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-FF4F4F?style=for-the-badge&logo=qdrant&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-0DB7ED?style=for-the-badge&logo=docker&logoColor=white)
![UV](https://img.shields.io/badge/UV-DE5FE9?style=for-the-badge&logo=python&logoColor=white)

This project contains compact, production-style examples showing how to call Google Vertex AI Gemini models and how to implement a lightweight RAG workflow using Qdrant.

## Overview
The goal is to demonstrate two practical patterns:

- A minimal Gemini call that produces a technical summary from a ticket.
- A simple RAG flow that embeds incidents, retrieves similar items from Qdrant, enriches context, and stores results back into the vector DB.

## Features
- Minimal Gemini example for technical ticket summarization.
- RAG flow with embeddings, similarity search, and context enrichment.
- Qdrant-backed vector storage with service-based filtering.
- Local Qdrant setup via Docker Compose.

## Contents

- `api_01/` - minimal Vertex AI prompt and response.
- `api_02/` - RAG pipeline with embeddings + Qdrant storage.

## Entrypoints

- App entrypoints (run from `src-vertex/`):
  - `uv run python -m api_01.main`
  - `uv run python -m api_02.main`
- Qdrant container (Docker Compose file lives in `api_02/docker/`):
  - Run from that folder: `docker compose up -d`
  - Or from `src-vertex/`: `docker compose -f api_02/docker/docker-compose.yaml up -d`

## Requirements

- Python 3.14.2
- `uv` (recommended) or another Python environment manager
- Google Cloud project with Vertex AI enabled
- Access to a Gemini model in the selected region
- Qdrant (local Docker recommended)
- Optional: Google Cloud SDK (`gcloud`) for Application Default Credentials (`gcloud auth application-default login`)

## Getting Started (Windows)

### 1) Install dependencies

```powershell
uv venv
uv sync
```

To include dev dependencies:

```powershell
uv sync --group dev
```

### 2) Start Qdrant

From `api_02/docker`:

```powershell
docker compose up -d
```

Or from `src-vertex`:

```powershell
docker compose -f api_02/docker/docker-compose.yaml up -d
```

The compose file reads environment variables from `src-vertex/.env` (explicit `env_file`), so you can override the host port via `QDRANT_PORT`.

### 3) Configure environment variables

Copy `.env.template` to `.env` and fill in the values.

### 4) Run the minimal example

```powershell
uv run python -m api_01.main
```

### 5) Run the RAG example

```powershell
uv run python -m api_02.main
```

## Linting

```powershell
uv run ruff check .\src-vertex\
```

## Type Checking

```powershell
$env:PYTHONPATH=".\src-vertex"
uv run ty check .\src-vertex\
```

## Pre-commit

```powershell
uv run pre-commit install
uv run pre-commit autoupdate
uv run pre-commit run --all-files
```

## How `api_02` Works

1) Convert an incident into text.
2) Generate embeddings using `text-multilingual-embedding-002`.
3) Retrieve similar incidents from Qdrant (filtered by `service`).
4) Build enriched context and generate a summary with Gemini.
5) Store the incident, embedding, and summary back in Qdrant.

Note: Qdrant point IDs must be `int` or UUID. The implementation derives a stable UUID from the incident ID and preserves the original in `payload.incident_id`.

## Troubleshooting

- `NOT_FOUND: Publisher Model ... was not found or your project does not have access`
  - The model name or region is invalid, or the project lacks access. Ensure the model is available in the selected region and the project has permissions.

## Notes

- The examples are intentionally small and geared for learning and demos.
- Do not commit real credentials or `.env` to public repositories.
