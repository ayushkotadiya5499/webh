# LangGraph Usage

This chatbot backend uses LangGraph to wrap the chat request flow in a single, testable graph.

## What the graph does

The current backend graph is intentionally simple:

1. Accept a validated `ChatRequest`
2. Invoke the Groq-backed reply generator
3. Return a normalized `ChatResponse`

The graph lives in:

- `chatbot/backend/app/graph/conversation_graph.py`

## Why use LangGraph here

LangGraph gives the backend a clear orchestration layer for:

- future multi-step conversation flows
- tool calling
- conditional routing
- streaming or branching response paths
- easier expansion without turning the service layer into a monolith

## Current flow

The current graph is a single linear path:

- `START`
- `generate_response`
- `END`

That keeps the service production-ready while still leaving room for richer agent behavior later.

## The `Command` pattern

`Command` is the LangGraph primitive for doing two things at once:

- update state
- route execution to the next node

Use it when a node needs to decide the next step dynamically.

### Example

```python
from typing import Literal
from langgraph.types import Command

def router(state) -> Command[Literal["answer", "fallback"]]:
    if state["should_answer"]:
        return Command(update={"route": "answer"}, goto="answer")
    return Command(update={"route": "fallback"}, goto="fallback")
```

### When to use `Command`

Use `Command` when a node must:

- compute a result
- store that result in state
- choose the next node based on the same decision

### When not to use `Command`

Do not use `Command` for simple fixed flows. In those cases, static edges are cleaner:

```python
graph.add_edge(START, "generate_response")
graph.add_edge("generate_response", END)
```

## `Send` vs `Command`

Use `Send` when you want fan-out to multiple workers.

Use `Command` when you want one node to update state and choose a route.

- `Command` = routing + state update
- `Send` = parallel fan-out

## Current backend graph file

The backend graph runner is here:

- `chatbot/backend/app/graph/conversation_graph.py`

It currently uses a single `generate_response` node and static edges. That is the simplest production baseline.

## Extending the graph

Suggested future nodes:

- `classify_intent`
- `load_memory`
- `retrieve_context`
- `generate_response`
- `post_process`
- `stream_tokens`

### Example future shape

```python
START -> classify_intent -> retrieve_context -> generate_response -> END
```

For a richer agent, `classify_intent` can return a `Command` to route to different branches.

## Related API endpoints

- `GET /api/v1/health`
- `POST /api/v1/chat`
- `POST /api/v1/chat?stream=true`

## Local development notes

- Backend port: `4000`
- Frontend port: `4001`
- Do not create a Python virtual environment
- Keep secrets in local environment variables only

## Environment variables

Backend:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-70b-versatile
GROQ_TEMPERATURE=0.2
GROQ_MAX_TOKENS=1024
CORS_ORIGINS=http://localhost:4001
```

Frontend:

```env
VITE_API_BASE_URL=http://localhost:4000
VITE_CHAT_ENDPOINT=/api/v1/chat
```

## Verification commands

Backend:

```bash
cd chatbot/backend
pytest -q
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 4000
```

Frontend:

```bash
cd chatbot/frontend
npm install
npm run build
npm run dev
```

## Summary

The backend already uses LangGraph in a production-safe way. The graph is small today, but the structure is ready for `Command`, `Send`, and more advanced routing as the chatbot grows.
