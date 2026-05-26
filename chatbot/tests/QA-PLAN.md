# QA Plan

Use this plan when validating a chatbot change set.

## Preconditions

- Backend is configured with `GROQ_API_KEY`
- Backend listens on `http://localhost:4000`
- Frontend listens on `http://localhost:4001`
- Frontend uses `VITE_API_BASE_URL=http://localhost:4000`

## Step-by-step checks

### 1) Backend startup

- Start the API
- Confirm it binds to port `4000`
- Confirm logs show a clean startup
- Confirm health or status endpoint responds successfully

### 2) Backend validation

- Send a valid chat request
- Confirm the response shape matches the API contract
- Send an invalid payload
- Confirm the server returns a useful 4xx response

### 3) Frontend startup

- Start the UI
- Confirm it binds to port `4001`
- Confirm the page loads without console errors

### 4) End-to-end chat flow

- Enter a message in the UI
- Send the message
- Confirm the backend receives the request
- Confirm the assistant response renders in the chat view

### 5) Error handling

- Disconnect or invalidate the backend temporarily
- Confirm the UI shows a clear error state
- Restore the backend and confirm recovery

### 6) Regression checks

- Verify the brutalist styling remains intact
- Verify inputs, buttons, and message history remain usable
- Verify no secrets appear in browser console or server logs

## Exit criteria

- All core flows work on fresh local setup
- No blocking runtime errors
- Documentation matches actual commands and ports
- No virtual environment is required