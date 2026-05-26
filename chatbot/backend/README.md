# Chatbot Backend

Production-oriented FastAPI backend for the chatbot service.

## Stack

- FastAPI
- LangGraph
- Groq
- Pydantic v2
- Uvicorn

## Layout

- `app/main.py` — FastAPI application entrypoint (`app` export)
- `app/core/` — configuration and shared backend utilities
- `app/schemas/` — typed API models
- `app/services/` — provider integrations
- `app/graph/` — LangGraph orchestration
- `app/api/routes/` — API route modules
- `tests/` — API tests

## Environment variables

Configure these in your shell or deployment platform:

- `GROQ_API_KEY` — required for live chat generation
- `GROQ_MODEL` — optional, defaults to `llama-3.1-70b-versatile`
- `GROQ_TEMPERATURE` — optional, defaults to `0.2`
- `GROQ_MAX_TOKENS` — optional, defaults to `1024`
- `CORS_ORIGINS` — optional comma-separated list, defaults to `http://localhost:4001,http://127.0.0.1:4001`

## Run locally

From `chatbot/backend`:

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 4000 --reload
```

The API will be available on port `4000`.

## Endpoints

- `GET /api/v1/health`
- `POST /api/v1/chat`
- `POST /api/v1/chat?stream=true`

### Chat request example

```json
{
  "messages": [
    { "role": "user", "content": "Hello!" }
  ]
}
```

### Response behavior

- If `GROQ_API_KEY` is missing, `/api/v1/chat` returns `503 Service Unavailable` with a clear error message.
- Streaming mode returns `text/event-stream` chunks for SSE-compatible clients.

## Tests

```bash
pytest