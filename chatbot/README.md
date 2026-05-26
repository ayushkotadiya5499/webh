# Chatbot Monorepo

Production-oriented chatbot workspace with two app targets:

- `chatbot/backend` — FastAPI + LangGraph + Groq API, default port `4000`
- `chatbot/frontend` — React + TypeScript + Vite, default port `4001`

## Quick rules

- **Do not create a Python virtual environment.**
- Keep backend and frontend env vars in local `.env` files.
- Run backend and frontend independently during development.

## Folder map

```text
chatbot/
├── backend/
│   ├── app/               # FastAPI app, routes, services, schemas
│   ├── tests/             # Backend tests
│   └── pyproject.toml     # Python dependency and tooling config
├── frontend/
│   ├── src/               # React app source
│   ├── public/            # Static assets
│   └── package.json       # Node scripts and dependencies
├── docs/                  # Setup, commands, QA guidance
└── tests/                 # Cross-project test plans and QA notes
```

## Start here

1. Read [`docs/SETUP.md`](./docs/SETUP.md)
2. Read [`docs/COMMANDS.md`](./docs/COMMANDS.md)
3. Review [`docs/QA.md`](./docs/QA.md)
4. Use [`tests/QA-PLAN.md`](./tests/QA-PLAN.md) as the execution checklist

## Runtime expectations

- Backend listens on `http://localhost:4000`
- Frontend listens on `http://localhost:4001`
- Frontend should point its API base URL at the backend on port `4000`

## Environment variables

Backend and frontend should read config from environment variables, not hard-coded values. See `docs/SETUP.md` for the recommended variables and defaults.

## QA focus

- API health and chat endpoint correctness
- Prompt/request validation
- CORS and frontend API wiring
- Error states, loading states, and empty states
- Consistent brutalist UI behavior across key screens