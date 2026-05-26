# Chatbot Frontend

A production-ready React + TypeScript + Vite frontend for the chatbot stack.

## Highlights

- Brutalist / cartoon-brutalist visual system
- Responsive one-page chat layout
- Persistent chat history in `localStorage`
- Accessible form controls and semantic messaging regions
- Loading and error states
- Configurable API base URL for the backend on port `4000`

## Prerequisites

- Node.js 18+
- npm

## Environment

Optional environment variables:

```bash
VITE_API_BASE_URL=http://localhost:4000
VITE_CHAT_ENDPOINT=/api/chat
```

If you do not set them, the app defaults to `http://localhost:4000/api/chat`.

## Development

From the repository root:

```bash
cd chatbot/frontend
npm install
npm run dev
```

The frontend runs on port `4001`.

## Build

```bash
npm run build
```

## Preview

```bash
npm run preview
```

## API Contract

The frontend posts chat history as JSON:

```json
{
  "messages": [
    { "role": "user", "content": "Hello" },
    { "role": "assistant", "content": "Hi!" }
  ]
}
```

The client can read multiple response shapes and will use the first available text field from:

- `reply`
- `message`
- `content`
- `response`
- `text`
- `output`

It also supports a `messages` array response and uses the last message content if present.