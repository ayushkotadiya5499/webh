# Commands

Use these commands from the relevant app directory unless noted otherwise.

## Backend

```bash
cd chatbot/backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 4000 --reload
```

### Common backend commands

```bash
cd chatbot/backend
pytest
python -m pytest -q
```

If the backend project defines formatting or linting tools, run them from `chatbot/backend` using the scripts in `pyproject.toml`.

## Frontend

```bash
cd chatbot/frontend
npm install
npm run dev -- --host 0.0.0.0 --port 4001
```

### Common frontend commands

```bash
cd chatbot/frontend
npm run build
npm run lint
npm test
```

## Full local workflow

1. Start the backend on port `4000`
2. Start the frontend on port `4001`
3. Open the frontend in a browser
4. Verify the UI can send a request to the backend

## Notes

- Do not create a Python virtual environment.
- Keep backend and frontend processes separate.
- Use `4000` for the API and `4001` for the UI to avoid port collisions.
- If the frontend cannot reach the backend, check `VITE_API_BASE_URL` and backend CORS settings.