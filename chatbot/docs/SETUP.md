# Setup

This project is designed to run as a monorepo-style workspace with separate backend and frontend apps.

## Requirements

- Python 3.11+ for the backend
- Node.js 20+ and npm for the frontend
- A Groq API key for model access

## Important

- **Do not create a Python virtual environment.**
- Keep setup simple and reproducible.
- Use `.env` files for local configuration.

## Backend environment variables

Create `chatbot/backend/.env` with values similar to:

```env
APP_ENV=development
PORT=4000
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-70b-versatile
CORS_ORIGINS=http://localhost:4001
LOG_LEVEL=info
```

### Backend notes

- `PORT` should be `4000` in development.
- `CORS_ORIGINS` should include the frontend origin.
- Keep any secrets out of git.

## Frontend environment variables

Create `chatbot/frontend/.env.local` with values similar to:

```env
VITE_API_BASE_URL=http://localhost:4000
VITE_APP_NAME=Chatbot
```

### Frontend notes

- The frontend should call the backend through `VITE_API_BASE_URL`.
- Keep the frontend pointed at `http://localhost:4000` during local development.
- Avoid hard-coding backend URLs in components.

## Suggested directory layout

```text
chatbot/
├── backend/
│   ├── .env
│   ├── app/
│   └── tests/
├── frontend/
│   ├── .env.local
│   └── src/
└── docs/
```

## First-run checklist

- Confirm Python and Node versions
- Add the backend env file
- Add the frontend env file
- Install backend and frontend dependencies
- Start backend on `4000`
- Start frontend on `4001`
- Verify the frontend can reach the backend API