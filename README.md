# Agentic MCQ Generation Workflow

A clean, spec-driven rebuild. Memory (reading material + rubric) lives in a LangGraph
`PostgresStore`; a small Flask API + React app browse it.

## Setup

```bash
# 1. Python deps (from the repo root: agentic-mcq-generation-workflow/)
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

# 2. Configure .env (copy the template, fill in DSN + embedding key)
cp .env.example .env   # then edit
```

## Feature 1 — ingest data into memory (one-time)

```bash
. .venv/bin/activate && export PYTHONPATH=.
python -m backend.ingestion.cli --tree reading_materials/ \
    --curriculum Gen-AI-Course-Curriculum.xlsx          # add --dry-run to preview
```

## Feature 2 — run the web app (two terminals)

```bash
# Terminal 1 — Flask API on :5000
. .venv/bin/activate && export PYTHONPATH=.
python -m backend.api.app

# Terminal 2 — Vite React dev server on :5173 (proxies /api → :5000)
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 — pick a course → session to read its material, upload a new
session (stored without embeddings, viewable immediately), or view the rubric at `/rubric`.
